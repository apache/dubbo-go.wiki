"""Storage layout, independent of globally unique GitHub Wiki page names."""
import json
import re
from pathlib import Path
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[1]
WIKI = 'https://github.com/apache/dubbo-go/wiki/'
RAW = 'https://raw.githubusercontent.com/wiki/apache/dubbo-go/'
GUIDES = {'Getting-Started', 'Guides', 'Architecture', 'Configuration-and-Discovery',
          'Governance-and-Operations', 'Tooling', 'Troubleshooting',
          'Versions-and-Migration', 'Community'}

def page_path(name):
    if name in {'Home', '_Sidebar', '_Footer'}:
        folder = ''
    elif name in GUIDES:
        folder = 'guides'
    elif name in {'Maintenance', 'Sources', 'Validation-Report'}:
        folder = 'maintenance'
    elif name == 'Website-Index':
        folder = 'website'
    elif name.startswith('Website-'):
        if '-docs-languages-golang-' in name:
            folder = 'website/historical'
        elif '-golang-sdk-' in name:
            folder = 'website/sdk'
        elif '-blog-' in name and any(x in name for x in ['-golang-', '-dubbo-go-', '-dubbogo-']):
            folder = 'website/articles'
        else:
            folder = 'website/related'
    elif name == 'Repository-Docs' or name.startswith('Repository-'):
        folder = 'repository/tools' if name.startswith('Repository-tools-') else 'repository'
    elif name == 'Discussions' or name.startswith('Discussion-'):
        folder = 'discussions'
    elif name == 'Releases':
        folder = 'releases'
    elif name.startswith('Release-'):
        if name.startswith(('Release-tools-', 'Release-cmd-')):
            folder = 'releases/tools'
        elif re.search(r'rc|alpha|beta', name, re.I):
            folder = 'releases/prereleases'
        else:
            folder = 'releases/framework'
    else:
        legacy = json.loads((ROOT / 'sources/manifest.json').read_text(encoding='utf-8'))['files']
        names = {re.sub(r'[<>:"/\\|?*]', '', Path(f['path']).stem) for f in legacy if f['repo'] == 'dubbo-go.wiki'}
        if name == 'Archive' or name.startswith('Archive-') or name in names:
            folder = 'archive'
        else:
            raise ValueError('Assign a document category before generating: ' + name)
    return ROOT / folder / (name + '.md')

def pages():
    return sorted(p for p in ROOT.rglob('*.md') if p.relative_to(ROOT).parts[0] not in {'sources', 'tools', '.git', '.preview'})

def normalize_links(body, names, assets):
    """Use GitHub's documented full Wiki URLs; don't add storage folders to routes."""
    chunks = re.split(r'(^[ \t]*(?:```|~~~).*?$)', body, flags=re.M)
    fenced = False
    def link(url):
        base, sep, anchor = url.partition('#')
        candidate = unquote(base).removesuffix('.md')
        if candidate in names:
            return WIKI + quote(candidate) + (sep + anchor if sep else '')
        if url.startswith(RAW) and unquote(base[len(RAW):]) in assets:
            return RAW + 'assets/archive/' + quote(unquote(base[len(RAW):]))
        return url
    for i, chunk in enumerate(chunks):
        if re.match(r'^[ \t]*(?:```|~~~)', chunk):
            fenced = not fenced
        elif not fenced:
            chunk = re.sub(r'(!?\[[^\]\n]*\]\()([^\s)]+)', lambda m: m[1] + link(m[2]), chunk)
            chunk = re.sub(r'^(\s*\[[^\]]+\]:\s*)(\S+)', lambda m: m[1] + link(m[2]), chunk, flags=re.M)
            chunk = re.sub(r'((?:href|src)=[\"\'])([^\"\']+)', lambda m: m[1] + link(m[2]), chunk)
            chunks[i] = chunk
    return ''.join(chunks)

def organize():
    manifest = json.loads((ROOT / 'sources/manifest.json').read_text(encoding='utf-8'))
    assets = {f['path'] for f in manifest['files'] if f['repo'] == 'dubbo-go.wiki' and not f['path'].endswith('.md')}
    moves = [(p, page_path(p.stem)) for p in pages()]
    moves += [(ROOT / a, ROOT / 'assets/archive' / a) for a in assets if (ROOT / a).exists()]
    # Validate every source and destination before moving anything; never overwrite.
    for src, dest in moves:
        if ROOT.resolve() not in src.resolve().parents or ROOT.resolve() not in dest.resolve().parents:
            raise ValueError('Path outside wiki workspace')
        if src != dest and dest.exists():
            raise FileExistsError(dest)
    for src, dest in moves:
        if src != dest:
            data = src.read_bytes()
            dest.parent.mkdir(parents=True, exist_ok=True)
            src.rename(dest)
            assert dest.read_bytes() == data
    current = pages()
    names = {p.stem for p in current}
    for p in current:
        body = p.read_text(encoding='utf-8')
        updated = normalize_links(body, names, assets)
        if updated != body:
            p.write_text(updated, encoding='utf-8', newline='\n')

if __name__ == '__main__':
    organize()
