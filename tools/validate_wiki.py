"""Offline document integrity and navigation check; no network or third-party deps."""
import collections
import hashlib
import json
import re
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

import build_wiki as build
from wiki_layout import pages as all_pages, page_path, normalize_links, WIKI, RAW

ROOT = Path(__file__).resolve().parents[1]

def prose(body):
    # Skip fenced examples while checking real navigational links.
    return re.sub(r'(?ms)^\s*(```|~~~)[^\n]*\n.*?^\s*\1[^\n]*$', '', body)

def main():
    errors, warnings = [], []
    m = json.loads((ROOT / 'sources/manifest.json').read_text(encoding='utf-8'))
    for f in m.get('api_snapshots', []):
        data = (ROOT / f['snapshot']).read_bytes()
        if hashlib.sha256(data).hexdigest() != f['sha256']:
            errors.append('API snapshot hash mismatch: ' + f['snapshot'])
    for f in m['files']:
        data = (ROOT / f['snapshot']).read_bytes()
        if hashlib.sha256(data).hexdigest() != f['sha256'] or len(data) != f['size']:
            errors.append('Source hash mismatch: ' + f['path'])
    old = [f for f in m['files'] if f['repo'] == 'dubbo-go.wiki']
    with zipfile.ZipFile(ROOT / 'sources/legacy-wiki-original.zip') as z:
        if set(z.namelist()) != {f['path'] for f in old}:
            errors.append('Legacy ZIP file list mismatch')
        for f in old:
            if z.read(f['path']) != (ROOT / f['snapshot']).read_bytes():
                errors.append('Legacy ZIP byte mismatch: ' + f['path'])
            if not f['path'].endswith('.md') and (ROOT / 'assets/archive' / f['path']).read_bytes() != z.read(f['path']):
                errors.append('Legacy attachment mismatch: ' + f['path'])
    files = all_pages()
    pages = {p.stem: p for p in files}
    lower = collections.Counter(p.stem.lower() for p in files)
    errors.extend('Wrong document folder: ' + str(p.relative_to(ROOT)) for p in files if p != page_path(p.stem))
    errors.extend('Case-insensitive page collision: ' + n for n, c in lower.items() if c > 1)
    generated = collections.Counter(build.key(f) for f in m['files'] if f['path'].endswith(('.md', '.markdown')))
    errors.extend('Source page collision: ' + n for n, c in generated.items() if c > 1)
    errors.extend('Source reader missing: ' + n for n in generated if n not in pages)
    ds = json.loads((ROOT / 'sources/discussions.json').read_text(encoding='utf-8'))
    rs = json.loads((ROOT / 'sources/releases.json').read_text(encoding='utf-8'))
    coverage = json.loads((ROOT / 'sources/discussion-coverage.json').read_text(encoding='utf-8-sig'))['data']['repository']['discussions']
    if coverage['totalCount'] != len(ds):
        errors.append('GitHub discussion totalCount mismatch')
    by_number = {d['number']: d for d in ds}
    for remote in coverage['nodes']:
        local = by_number.get(remote['number'])
        if not local or remote['comments']['totalCount'] != len(local['comments']):
            errors.append('GitHub comment totalCount mismatch: ' + str(remote['number']))
            continue
        by_id = {c['id']: c for c in local['comments']}
        for c in remote['comments']['nodes']:
            if c['id'] not in by_id or c['replies']['totalCount'] != len(by_id[c['id']]['replies']):
                errors.append('GitHub reply totalCount mismatch: ' + c['id'])
    counts = {'discussions': len(ds), 'closed_discussions': sum(d['closed'] for d in ds), 'comments': sum(len(d['comments']) for d in ds), 'replies': sum(len(c['replies']) for d in ds for c in d['comments']), 'releases': len(rs)}
    if counts != m['counts']:
        errors.append('Manifest counts mismatch')
    for d in ds:
        p = pages.get('Discussion-' + str(d['number']))
        if not p:
            errors.append('Discussion missing: ' + str(d['number']))
            continue
        body = p.read_text(encoding='utf-8')
        for c in d['comments']:
            for item in [c] + c['replies']:
                if item['url'] not in body or build.discussion_text(item['body']).strip() not in body:
                    errors.append('Comment/reply missing: ' + item['url'])
        if d['answer'] and d['answer']['url'] not in body:
            errors.append('Accepted answer missing: ' + str(d['number']))
    for r in rs:
        p = pages.get('Release-' + r['tag_name'].replace('/', '-'))
        if not p or (r['body'] or '').replace('\r\n','\n').replace('\r','').strip() not in p.read_text(encoding='utf-8'):
            errors.append('Release missing/incomplete: ' + r['tag_name'])
    graph = {}
    internal = 0
    for name, p in pages.items():
        body = prose(p.read_text(encoding='utf-8'))
        graph[name] = set()
        links = re.findall(r'(?<!!)\[[^\]\n]*\]\(([^\s)]+)', body)
        links += re.findall(r'^\s*\[[^\]]+\]:\s*(\S+)', body, re.M)
        for link in links:
            link = unquote(link.strip('<>'))
            if link.startswith(WIKI):
                dest = link[len(WIKI):].split('#')[0]
                if dest in pages:
                    graph[name].add(dest)
                    internal += 1
                else:
                    errors.append(f'Broken Wiki link: {name} -> {link}')
                continue
            if link.startswith(RAW):
                if not (ROOT / link[len(RAW):].split('#')[0]).is_file():
                    errors.append(f'Broken Wiki asset: {name} -> {link}')
                continue
            if link.startswith(('http:', 'https:', 'mailto:', '#', '//', 'data:')):
                continue
            dest = link.split('#')[0]
            if not dest:
                continue
            if dest.endswith('.md'):
                dest = dest[:-3]
            if dest in pages:
                graph[name].add(dest)
                internal += 1
            elif (ROOT / dest).exists():
                pass
            else:
                errors.append(f'Broken local link: {name} -> {link}')
        if name != 'Validation-Report' and ('{{<' in body or '{{%' in body):
            warnings.append('Source Hugo shortcode retained: ' + name)
    reached, pending = set(), ['Home', '_Sidebar', '_Footer']
    while pending:
        name = pending.pop()
        if name in reached:
            continue
        reached.add(name)
        pending.extend(graph.get(name, ()))
    errors.extend('Unreachable page: ' + name for name in pages if name not in reached and name != 'Validation-Report')
    report = '# 文档校验报告\n\n[首页](Home) · [维护](Maintenance)\n\n'
    report += f'- 校验结果：{"通过" if not errors else "未通过"}\n- 分类目录 Markdown 页面：{len(pages)}\n- 可解析内部页面链接：{internal}\n- 来源文件 SHA-256：{len(m["files"])}\n- 旧 Wiki ZIP：{len(old)} 个文件逐字节一致\n'
    report += '\n' + '\n'.join(f'- {k}：{v}' for k, v in counts.items())
    report += '\n\n校验范围：本地导航、来源完整性、收录数量和归档字节。未检查所有外部链接存活，也未运行所有历史示例。\n'
    if errors:
        report += '\n## 错误\n\n' + '\n'.join('- ' + e for e in errors)
    if warnings:
        report += '\n## 原文渲染限制\n\n以下原文仍含 Hugo 特有语法；请结合对应上游来源阅读：\n\n' + '\n'.join('- ' + w for w in warnings)
    page_path('Validation-Report').write_text(normalize_links(report + '\n', set(pages), set()), encoding='utf-8', newline='\n')
    print(json.dumps({'pages':len(pages), 'internal_links':internal, 'errors':errors, 'warnings':warnings, 'counts':counts}, ensure_ascii=False, indent=2))
    raise SystemExit(bool(errors))

if __name__ == '__main__':
    main()
