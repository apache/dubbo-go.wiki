"""Collect public source material. Run with Python 3 and authenticated gh CLI.

No checkout/reset/index operations; existing source snapshots are overwritten only
by explicitly running this collector. Draft releases are deliberately excluded.
"""
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOS = ROOT.parent
OUT = ROOT / 'sources'

def run(*args):
    return subprocess.check_output(args)

def gh(endpoint):
    return json.loads(run('gh', 'api', endpoint))

def gql(query):
    result = json.loads(run('gh', 'api', 'graphql', '-f', 'query=' + query))
    if result.get('errors'):
        raise RuntimeError(result['errors'])
    return result['data']

def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def connection(query, extract):
    items, cursor = [], None
    while True:
        page = extract(gql(query.replace('CURSOR', json.dumps(cursor))))
        items.extend(page['nodes'])
        if not page['pageInfo']['hasNextPage']:
            return items
        cursor = page['pageInfo']['endCursor']

def git(repo, *args):
    return run('git', '-C', str(repo), *args)

def seal(manifest):
    paths = [OUT / 'discussions.json', OUT / 'releases.json', OUT / 'discussion-coverage.json']
    paths.extend(sorted((OUT / 'versions').glob('*')))
    manifest['api_snapshots'] = [{'snapshot': p.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'size': p.stat().st_size} for p in paths if p.is_file()]

def main():
    OUT.mkdir(exist_ok=True)
    manifest = {'collected_at': datetime.now(timezone.utc).isoformat(), 'repositories': {}, 'files': []}
    # Never archive the rebuilt wiki as though it were the original legacy wiki.
    legacy = 'ba45a827cde0d3b2d93febc63c32b540ee79b482'
    for name, ref in [('dubbo-go.wiki', legacy), ('dubbo-go', 'HEAD'), ('dubbo-website', 'FETCH_HEAD')]:
        repo = REPOS / name
        sha = git(repo, 'rev-parse', ref).decode().strip()
        manifest['repositories'][name] = sha
        paths = git(repo, 'ls-tree', '-rz', '--name-only', sha).decode().split('\0')
        for path in filter(None, paths):
            selected = name == 'dubbo-go.wiki' or (name == 'dubbo-go' and (path.lower().endswith(('.md', '.markdown')) or path in ['go.mod', 'LICENSE', 'NOTICE'] or (path.startswith('tools/') and path.endswith('/go.mod'))))
            if name == 'dubbo-website':
                selected = path.startswith('content/') and path.lower().endswith(('.md', '.markdown')) and any(s in path.lower() for s in ['golang', 'dubbo-go', 'dubbogo'])
                if path.startswith('content/') and path.lower().endswith(('.md', '.markdown')) and not selected:
                    body = git(repo, 'show', sha + ':' + path)
                    # Include substantive Go SDK mentions outside the dedicated trees.
                    selected = bool(re.search(rb'(?i)dubbo[ -]?go|dubbogo', body))
                if path in ['LICENSE', 'NOTICE']:
                    selected = True
            if not selected:
                continue
            body = git(repo, 'show', sha + ':' + path)
            safe = re.sub(r'[<>:"\\|?*]', lambda m: '%%%02X' % ord(m[0]), path)
            if path.lower().endswith(('.md', '.markdown')):
                safe += '.txt'
            dest = OUT / name / safe
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(body)
            manifest['files'].append({'repo': name, 'path': path, 'snapshot': dest.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(body).hexdigest(), 'size': len(body)})
        print(name, sha, sum(f['repo'] == name for f in manifest['files']), flush=True)
    releases = []
    for page in range(1, 100):
        batch = gh(f'repos/apache/dubbo-go/releases?per_page=100&page={page}')
        releases.extend(r for r in batch if not r['draft'])
        if len(batch) < 100:
            break
    save(OUT / 'releases.json', releases)
    query = '''query { repository(owner:"apache",name:"dubbo-go") { discussions(first:100,after:CURSOR,orderBy:{field:CREATED_AT,direction:ASC}) { totalCount pageInfo { hasNextPage endCursor } nodes { number title body url createdAt updatedAt closed closedAt isAnswered author { login } category { name } answer { id url body author { login } } } } } }'''
    discussions = connection(query, lambda d: d['repository']['discussions'])
    for d in discussions:
        q = '''query { repository(owner:"apache",name:"dubbo-go") { discussion(number:NUMBER) { comments(first:100,after:CURSOR) { pageInfo { hasNextPage endCursor } nodes { id url body createdAt updatedAt author { login } } } } } }'''.replace('NUMBER', str(d['number']))
        d['comments'] = connection(q, lambda x: x['repository']['discussion']['comments'])
        for c in d['comments']:
            q = '''query { node(id:ID) { ... on DiscussionComment { replies(first:100,after:CURSOR) { pageInfo { hasNextPage endCursor } nodes { id url body createdAt updatedAt author { login } } } } } }'''.replace('ID', json.dumps(c['id']))
            c['replies'] = connection(q, lambda x: x['node']['replies'])
        print('discussion', d['number'], len(d['comments']), flush=True)
    save(OUT / 'discussions.json', discussions)
    coverage = gql('''query { repository(owner:"apache",name:"dubbo-go") { discussions(first:100) { totalCount nodes { number comments(first:100) { totalCount nodes { id replies { totalCount } } } } } } }''')
    save(OUT / 'discussion-coverage.json', {'data': coverage})
    # Tag go.mod is evidence for runtime requirements, separately from main.
    for tag in ['v3.3.2', 'v3.3.1', 'v3.3.0', 'v3.2.0-rc1', 'v3.1.1', 'v3.0.0', 'v1.5.9']:
        data = gh('repos/apache/dubbo-go/contents/go.mod?ref=' + tag)
        import base64
        dest = OUT / 'versions' / (tag + '-go.mod')
        dest.parent.mkdir(exist_ok=True)
        dest.write_bytes(base64.b64decode(data['content']))
    manifest['counts'] = {'releases': len(releases), 'discussions': len(discussions), 'closed_discussions': sum(d['closed'] for d in discussions), 'comments': sum(len(d['comments']) for d in discussions), 'replies': sum(len(c['replies']) for d in discussions for c in d['comments'])}
    manifest['completed_at'] = datetime.now(timezone.utc).isoformat()
    seal(manifest)
    save(OUT / 'manifest.json', manifest)
    print(manifest['counts'])

if __name__ == '__main__':
    main()
