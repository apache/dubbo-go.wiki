"""Build source readers and indexes offline from sources/manifest.json.

Handwritten landing guides are not overwritten. Requires only
the Python standard library. Source text is evidence, never executable input.
"""
import hashlib
import json
import posixpath
import re
import zipfile
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from wiki_layout import page_path, organize

ROOT = Path(__file__).resolve().parents[1]
WIKI = 'https://github.com/apache/dubbo-go/wiki/'
RAW = 'https://raw.githubusercontent.com/wiki/apache/dubbo-go/'
M = json.loads((ROOT / 'sources/manifest.json').read_text(encoding='utf-8'))
FILES = M['files']
PAGES = {}

def text(f):
    return (ROOT / f['snapshot']).read_text(encoding='utf-8-sig')

def write(name, body):
    dest = page_path(name)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(body.replace('\r\n', '\n').replace('\r', '').rstrip() + '\n', encoding='utf-8', newline='\n')

def clean(s):
    return str(s).replace('|', '\\|').replace('\n', ' ').strip()

def frontmatter(body):
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n', body, re.S)
    if match:
        title = re.search(r'^title:\s*(.*)$', match[1], re.M)
        return (title[1].strip().strip('\"\'') if title else None), body[match.end():]
    return None, body

def title(f):
    body = text(f)
    heading = frontmatter(body)[0]
    if not heading:
        found = re.search(r'^#+\s+(.+)$', body, re.M)
        heading = found[1] if found else f['path']
    return clean(re.sub(r'\[([^]]+)\]\([^)]*\)', r'\1', heading))

def key(f):
    path = f['path']
    if f['repo'] == 'dubbo-go.wiki':
        name = Path(path).stem
        return 'Archive-' + re.sub(r'[<>:"/\\|?*]', '', name) if name in ['Home', '_Sidebar'] else re.sub(r'[<>:"/\\|?*]', '', name)
    prefix = 'Website' if f['repo'] == 'dubbo-website' else 'Repository'
    slug = re.sub('[^a-zA-Z0-9_-]+', '-', path.removesuffix('.md')).strip('-')
    return prefix + '-' + slug

def source(f):
    repo = f['repo']
    if repo.endswith('.wiki'):
        return RAW + quote(f['snapshot'])
    return f'https://github.com/apache/{repo}/blob/{M["repositories"][repo]}/' + quote(f['path'])

def rewrite(body, f):
    repo, path = f['repo'], f['path']
    sha = M['repositories'][repo]
    # This upstream page has a missing opening YAML fence. Repair the reader only.
    if path.endswith('/samples/mock.md') and '[https.md](https.md)yaml' in body:
        body = body.replace('[https.md](https.md)yaml', '[https.md](https.md)\n\n```yaml')
        body = '> 阅读页排版修订：为原文 API Config 补齐 YAML 代码围栏；原始快照未改。\n\n' + body
    def target(url, image=False):
        if not url or url.startswith(('#', 'mailto:', 'data:')):
            return url
        if url.startswith('//'):
            return 'https:' + url
        if re.match(r'https?://', url):
            if repo.endswith('.wiki'):
                match = re.match(r'https?://github.com/(?:dubbo/go-for-apache-dubbo|dubbo/dubbo-go|apache/dubbo-go)/wiki(?:/(.*))?$', url)
                if match:
                    name = unquote(match[1] or 'Home').split('#')[0]
                    for old in FILES:
                        if old['repo'] == repo and Path(old['path']).stem == name:
                            return key(old)
            return url
        if '{{' in url:
            return url
        parts = urlsplit(url)
        urlpath = unquote(parts.path)
        if repo == 'dubbo-website' and urlpath.startswith('/'):
            return 'https://dubbo.apache.org' + url
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), urlpath))
        for candidate in [resolved, resolved + '.md', resolved.rstrip('/') + '/_index.md']:
            if (repo, candidate) in PAGES and not image:
                return PAGES[repo, candidate] + ('#' + parts.fragment if parts.fragment else '')
        if repo.endswith('.wiki'):
            return RAW + quote(resolved)
        host = 'https://raw.githubusercontent.com' if image else 'https://github.com'
        mid = '' if image else '/blob'
        return f'{host}/apache/{repo}{mid}/{sha}/' + quote(resolved) + ('#' + parts.fragment if parts.fragment else '')
    # Do not rewrite examples inside code fences.
    chunks = re.split(r'(^[ \t]*(?:```|~~~).*?$)', body, flags=re.M)
    fenced = False
    for i, chunk in enumerate(chunks):
        if re.match(r'^[ \t]*(?:```|~~~)', chunk):
            fenced = not fenced
            continue
        if fenced:
            continue
        # Resolve Hugo links before Markdown link rewriting.
        def ref(m):
            refpath = m[1]
            if refpath.startswith('/') and repo == 'dubbo-website':
                language = path.split('/')[1]
                candidate = 'content/' + language + refpath
                if (repo, candidate) in PAGES:
                    return PAGES[repo, candidate]
                return 'https://dubbo.apache.org/' + language + refpath.removesuffix('.md') + '/'
            return target(refpath)
        chunk = re.sub(r'{{[<%]\s*(?:relref|ref)\s+[\"\']([^\"\']+)[\"\']\s*[>%]}}', ref, chunk)
        chunk = re.sub(r'(!?\[[^\]\n]*\]\()([^\s)]+)([^)\n]*\))', lambda m: m[1] + (m[2] if m[2] in PAGES.values() else target(m[2], m[1].startswith('!'))) + m[3], chunk)
        chunk = re.sub(r'^(\s*\[[^\]]+\]:\s*)(\S+)', lambda m: m[1] + target(m[2]), chunk, flags=re.M)
        chunk = re.sub(r'((?:href|src)=[\"\'])([^\"\']+)', lambda m: m[1] + target(m[2], m[1].startswith('src')), chunk)
        # Hugo-only layout wrappers are removed; substantive shortcode arguments remain visible.
        chunk = re.sub(r'{{[<%]\s*/?(?:tabpane|tab|tabs|alert|pageinfo|cardpane|blocks/section|blocks/lead|page/toc)\b[\s\S]*?[>%]}}', '', chunk)
        chunk = re.sub(r'{{[<%]\s*youtube\s+id="([^"]+)"[^}]*[>%]}}', lambda m: '[视频](https://www.youtube.com/watch?v=' + m[1] + ')', chunk)
        def card(m):
            attrs = dict(re.findall(r'(\w+)="([^"]*)"', m[1]))
            h = attrs.get('header', '')
            if attrs.get('url'):
                h = '[' + h + '](' + attrs['url'] + ')'
            return '\n\n### ' + h + '\n\n' + attrs.get('title', '') + '\n\n' + attrs.get('subtitle', '') + '\n\n'
        chunk = re.sub(r'{{[<%]\s*card\s+([\s\S]*?)[>%]}}', card, chunk)
        chunk = re.sub(r'{{[<%]\s*/card\s*[>%]}}', '', chunk)
        chunks[i] = chunk
    return ''.join(chunks)

def discussion_text(body):
    """Do not turn an author's local disk paths into misleading public links."""
    body = body.replace('\r\n', '\n').replace('\r', '')
    return re.sub(r'\[([^\]\n]+)\]\(((?:file:///|/?[A-Za-z]:[\\/]|/dubbo-go/)[^)]+)\)', lambda m: m[1] + '（原文作者本地路径：`' + m[2] + '`）', body)

def group(f):
    p = f['path']
    if '/docs/languages/golang/' in p:
        return '历史官网教程（1.5 / 3.0）'
    if '/golang-sdk/' in p:
        return 'Go SDK 手册（版本需核对）'
    if '/blog/' in p and any(s in p for s in ['golang', 'dubbo-go', 'dubbogo']):
        return '技术文章与发布介绍'
    return '关联资料（可能以 Java / Pixiu 为主）'

def main():
    # Original bytes are stored as .txt to avoid duplicate GitHub Wiki page basenames.
    for f in FILES:
        old = ROOT / f['snapshot']
        if old.suffix.lower() in ['.md', '.markdown']:
            new = old.with_name(old.name + '.txt')
            old.rename(new)
            f['snapshot'] = new.relative_to(ROOT).as_posix()
        if f['path'].lower().endswith(('.md', '.markdown')):
            PAGES[f['repo'], f['path']] = key(f)
    (ROOT / 'sources/manifest.json').write_text(json.dumps(M, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    index = {name: [] for name in ['Website-Index', 'Repository-Docs', 'Archive']}
    for f in FILES:
        repo = f['repo']
        if (repo, f['path']) not in PAGES:
            if repo == 'dubbo-go.wiki':
                dest = ROOT / 'assets/archive' / f['path']
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes((ROOT / f['snapshot']).read_bytes())
            continue
        name, heading = key(f), title(f)
        _, body = frontmatter(text(f))
        if repo == 'dubbo-go.wiki':
            status, hub = '历史档案：截至 2021-05-20 的旧 Wiki，命令、性能数据和路线图不代表当前版本。', 'Archive'
        elif repo == 'dubbo-website':
            status, hub = group(f) + '。原文按来源版本保留；使用前请读 [版本与升级](Versions-and-Migration)。', 'Website-Index'
        else:
            status, hub = '主仓库文档快照；main 的说明不自动适用于所有已发布版本。', 'Repository-Docs'
        extra = '\n> 此源页正文为空，仅为官网栏目占位；请通过目录进入子页面。\n' if not body.strip() else ''
        if f['path'].endswith('/_index.md'):
            children = [child for child in FILES if child['repo'] == repo and child['path'] != f['path'] and child['path'].startswith(f['path'].removesuffix('_index.md')) and (repo, child['path']) in PAGES]
            if children:
                extra += '\n## 本栏目资料\n\n' + '\n'.join(f'- [{title(child)}]({key(child)})' for child in children) + '\n\n'
        write(name, f'# {heading}\n\n> {status}\n> 来源：[原文]({source(f)}) · 提交 `{M["repositories"][repo][:12]}` · [返回目录]({hub})\n\n{extra}' + rewrite(body, f))
        index[hub].append((f, heading, name))
    oldfiles = [f for f in FILES if f['repo'] == 'dubbo-go.wiki']
    with zipfile.ZipFile(ROOT / 'sources/legacy-wiki-original.zip', 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for f in oldfiles:
            info = zipfile.ZipInfo(f['path'], (2021, 5, 20, 0, 0, 0))
            z.writestr(info, (ROOT / f['snapshot']).read_bytes())
    archive = '# 历史 Wiki 档案\n\n[首页](Home) · [文档维护](Maintenance)\n\n旧 Wiki 的 16 个文件（12 个 Markdown 页面和 4 个图片／演示附件）全部保留。原始字节、文件名及 SHA-256 记录在来源清单中；阅读页增加历史标记并修复内部导航。原来的普通页面名继续使用，旧首页和侧栏分别保存为 Archive-Home、Archive-_Sidebar。\n\n[下载完整原始 ZIP](' + RAW + 'sources/legacy-wiki-original.zip) · [文件与校验值清单](' + RAW + 'sources/manifest.json)\n\n含 `?` 的发布指南在 Windows 使用不含问号的阅读页名，ZIP 内保留原文件名。所有旧计划、依赖许可证清单、性能数字均为当时记录。\n\n| 原页面 | 阅读页 |\n| --- | --- |\n'
    for f, heading, name in index['Archive']:
        archive += f'| `{f["path"]}` | [{heading}]({name}) |\n'
    archive += '\n## 原始附件\n\n' + '\n'.join(f'- [{f["path"]}]({RAW}{quote(f["path"])})' for f in oldfiles if not f['path'].endswith('.md'))
    write('Archive', archive)
    for hub in ['Website-Index', 'Repository-Docs']:
        heading = '官网资料总目录' if hub == 'Website-Index' else '主仓库文档与工具'
        body = f'# {heading}\n\n[首页](Home) · [专题导读](Guides) · [版本与升级](Versions-and-Migration)\n\n共 {len(index[hub])} 篇，保留中英文原文。阅读页均带有不可变提交来源。官网目录同时覆盖旧手册、当前路径手册、博客和散落在其他目录中的 Dubbo-go 相关资料。关联资料不等于 Go SDK 功能承诺。\n'
        groups = {}
        for f, h, n in index[hub]:
            label = group(f) if hub == 'Website-Index' else ('工具' if f['path'].startswith('tools/') else '项目与开发')
            lang = '中文' if '/zh-cn/' in f['path'] or '_CN' in f['path'] else '英文／其他'
            groups.setdefault((label, lang), []).append((f, h, n))
        for (label, lang), rows in sorted(groups.items()):
            body += f'\n## {label} · {lang}\n\n| 文档 | 原路径 |\n| --- | --- |\n'
            for f, h, n in rows:
                body += f'| [{h}]({n}) | `{f["path"]}` |\n'
        write(hub, body)
    ds = json.loads((ROOT / 'sources/discussions.json').read_text(encoding='utf-8'))
    di = '# Discussions 知识库\n\n[首页](Home) · [问题排查](Troubleshooting) · [社区与贡献](Community)\n\n包含全部公开 Discussion（不限打开／关闭），以及全部分页评论、回复和已采纳答案。**关闭不等于解决；已采纳答案也只代表该讨论上下文。** 会议纪要、提案和计划不当作已发布功能。正文保留原作者和永久链接。\n\n'
    cats = {}
    for d in ds:
        cats.setdefault(d['category']['name'], []).append(d)
        state = ('已关闭' if d['closed'] else '打开') + ' / ' + ('有已采纳答案' if d['isAnswered'] else '无已采纳答案')
        body = f'# {d["title"]}\n\n[讨论目录](Discussions) · [GitHub 原讨论]({d["url"]})\n\n- 编号：#{d["number"]}\n- 分类：{d["category"]["name"]}\n- 状态：{state}\n- 创建：{d["createdAt"]}\n- 更新：{d["updatedAt"]}\n- 作者：{(d["author"] or {}).get("login", "已注销")}\n\n> 社区原始记录；其中的建议、未决提案和版本描述需结合 [版本与升级](Versions-and-Migration) 核对。快照日期：{M["collected_at"][:10]}。\n\n'
        if d['answer']:
            a = d['answer']
            body += f'## 已采纳答案\n\n[答案原文]({a["url"]}) · 作者：{(a["author"] or {}).get("login", "已注销")}\n\n{a["body"]}\n\n'
        body += '## 讨论正文\n\n' + d['body'] + '\n\n## 评论与回复\n\n'
        if not d['comments']:
            body += '本次采集时无评论。\n'
        for i, c in enumerate(d['comments'], 1):
            body += f'### 评论 {i} · {(c["author"] or {}).get("login", "已注销")}\n\n[永久链接]({c["url"]}) · {c["createdAt"]}\n\n{c["body"]}\n\n'
            for j, r in enumerate(c['replies'], 1):
                body += f'#### 回复 {i}.{j} · {(r["author"] or {}).get("login", "已注销")}\n\n[永久链接]({r["url"]}) · {r["createdAt"]}\n\n{r["body"]}\n\n'
        if re.search(r'\]\((?:file:///|/?[A-Za-z]:[\\/]|/dubbo-go/)', body):
            body = body.replace('## 讨论正文', '> 阅读说明：原文引用作者本地磁盘文件的链接已转为文字路径，避免产生无效 Wiki 导航；原始内容完整保存在 sources/discussions.json。\n\n## 讨论正文')
        write('Discussion-' + str(d['number']), discussion_text(body))
    for cat, rows in sorted(cats.items()):
        di += f'## {cat}\n\n| 讨论 | 创建日期 | 状态 | 答案 | 评论／回复 |\n| --- | --- | --- | --- | --- |\n'
        for d in sorted(rows, key=lambda d:d['createdAt'], reverse=True):
            di += f'| [#{d["number"]} {clean(d["title"])}](Discussion-{d["number"]}) | {d["createdAt"][:10]} | {"关闭" if d["closed"] else "打开"} | {"已采纳" if d["isAnswered"] else "未采纳"} | {len(d["comments"])} / {sum(len(c["replies"]) for c in d["comments"])} |\n'
        di += '\n'
    write('Discussions', di)
    rs = json.loads((ROOT / 'sources/releases.json').read_text(encoding='utf-8'))
    release_groups = {}
    for r in rs:
        tag = r['tag_name']
        name = 'Release-' + tag.replace('/', '-')
        typ = '工具模块' if '/' in tag else ('预发布' if r['prerelease'] or re.search(r'rc|alpha|beta', tag, re.I) else '框架正式版')
        release_groups.setdefault(typ, []).append((r, name))
        write(name, f'# {tag}\n\n[发布总目录](Releases) · [版本与升级](Versions-and-Migration) · [GitHub Release]({r["html_url"]})\n\n- 类型：{typ}\n- 发布日期：{r["published_at"]}\n- Release 标题：{r["name"]}\n\n> 以下为 GitHub 发布说明原文。它与主仓库 CHANGELOG 分别保存；如有差异，请核对目标 tag 的源码。\n\n' + (r['body'] or '该 Release 未填写正文。'))
    ri = '# 版本发布记录\n\n[首页](Home) · [版本与升级](Versions-and-Migration) · [仓库 CHANGELOG](Repository-CHANGELOG)\n\n完整收录全部公开、非草稿 GitHub Releases，包含预发布和独立工具模块；不把工具版本或 RC 当作框架最新稳定版本。仓库 CHANGELOG 另行保留，它与 Release 正文可能不同。\n\n'
    for typ in ['框架正式版', '预发布', '工具模块']:
        ri += f'## {typ}\n\n| 版本 | 发布日期 | 原文 |\n| --- | --- | --- |\n'
        for r, n in release_groups.get(typ, []):
            ri += f'| [{r["tag_name"]}]({n}) | {(r["published_at"] or "")[:10]} | [GitHub]({r["html_url"]}) |\n'
        ri += '\n'
    write('Releases', ri)
    inv = '# 来源与整理范围\n\n[首页](Home) · [维护方法](Maintenance)\n\n采集时间：`' + M['collected_at'] + '`。当前页面是公开资料的静态快照，不随远端自动变更。\n\n| 来源 | 提交／范围 | 文件数 |\n| --- | --- | --- |\n'
    for repo, sha in M['repositories'].items():
        inv += f'| {repo} | `{sha}` | {sum(f["repo"] == repo for f in FILES)} |\n'
    inv += '\n## GitHub 完整性\n\n' + '\n'.join(f'- {k}：{v}' for k, v in M['counts'].items())
    inv += '\n\n## 收录原则\n\n- 官网：所有路径含 golang、dubbo-go、dubbogo 的 Markdown；并扫描其他 content 下 Markdown 的 Dubbo-go 提及，作为关联资料。中英文都保留。\n- 主仓库：该提交全部 Markdown、主 go.mod 和 tools 子模块 go.mod。生成／渲染内容保留作者归属和提交来源。\n- Discussions：不使用状态过滤，逐层分页取得讨论、评论与回复。\n- Releases：REST 全分页、排除草稿；正文与 CHANGELOG 各自保留。\n- 旧 Wiki：全部 Git blob 按字节保存，ZIP 保留原始名称，SHA-256 用于校验。\n- 原文中的外部站点、图片、视频、附件以原链接为准；除旧 Wiki 的四个本地附件外，不宣称已离线镜像所有外部资产。\n- 只做来源整理与文档核对；未将所有历史示例逐一编译、部署或复测。\n\n[机器可读来源清单](' + RAW + 'sources/manifest.json) · [Discussion 原始数据](' + RAW + 'sources/discussions.json) · [Release 原始数据](' + RAW + 'sources/releases.json)\n'
    inv += '\n## 归属与许可资料\n\n来源页面保留项目、作者与原文链接。主仓库的 LICENSE／NOTICE 和官网 LICENSE 随来源快照保留；第三方链接及社区发言仍按其原始归属理解。\n\n' + '\n'.join(f'- [{f["repo"]} {f["path"]}]({source(f)})' for f in FILES if f['path'] in ['LICENSE', 'NOTICE']) + '\n'
    write('Sources', inv)
    organize()
    print('Generated', len(PAGES), 'source pages;', len(ds), 'discussions;', len(rs), 'releases')

if __name__ == '__main__':
    main()
