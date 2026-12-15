"""Enable public paper sites from main / in the othello registry. Default: preview.
For --apply, supply a fine-grained token via PAPER_PAGES_TOKEN, GH_TOKEN or
the hidden prompt, in that order. Preview and --check need no token.
"""
import argparse, collections, json, re, time
from paper_repos import api_open, auth, guard, owner, papers, select
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

parser = argparse.ArgumentParser(description=__doc__)
mode = parser.add_mutually_exclusive_group()
mode.add_argument('--apply', action='store_true', help='create missing sites')
mode.add_argument('--check', action='store_true', help='test public manuscript URLs')
parser.add_argument('repos', nargs='*', help='active repository names (default: all)')
args = parser.parse_args()
names = select(args.repos)
headers = {'Accept':'application/vnd.github+json','User-Agent':'paper-pages'}
if args.apply:
    headers.update(auth('pages'))

def api(path, body=None):
    req = Request('https://api.github.com/'+path, headers=headers)
    if body is not None:
        req.add_header('Content-Type','application/json')
        req.data = json.dumps(body).encode()
    try:
        with api_open(req, timeout=30) as response:
            return json.load(response)
    except HTTPError as ex:
        if ex.code == 409 and body is not None:
            return None
        raise SystemExit(f'{path}: {ex} {ex.read(400).decode(errors="replace")}') from None
    except (URLError, TimeoutError) as ex:
        raise SystemExit(f'{path}: {ex}. Rerun to resume.') from None

def eligible(r, name):
    return (r and r['full_name']==owner+'/'+name and r['visibility']=='public'
            and not r['archived'] and not r['disabled'] and not r['fork']
            and r['default_branch']=='main')

def check_pdf(url):
    try:
        req = Request(url, headers={'Range':'bytes=0-4','User-Agent':'paper-pages'})
        with urlopen(req,timeout=20) as resp:
            return resp.headers.get_content_type()=='application/pdf' and resp.read(5)==b'%PDF-'
    except (URLError,TimeoutError):
        return False

catalogue = '\n'.join((papers/'summary'/f).read_text() for f in ('ABSTRACTS.md','GUIDES.md'))
pdfs = collections.defaultdict(set)
for repo, path in re.findall(r'https://'+re.escape(owner)+r'\.github\.io/([^/]+)/([^) ]+\.pdf)\)', catalogue):
    pdfs[repo].add(path)

# Use the public list for discovery. A missing or private repo cannot be selected.
public = {}
page = 1
while True:
    batch = api(f'users/{owner}/repos?type=owner&per_page=100&page={page}')
    public.update({r['name']:r for r in batch})
    if len(batch)<100:
        break
    page += 1
counts = collections.Counter()
for name in names:
    r = public.get(name)
    if not eligible(r,name) or not pdfs[name]:
        status = 'skip-unavailable-or-ineligible'
    elif args.check:
        status = 'verified'
        for path in sorted(pdfs[name]):
            url = f'https://{owner}.github.io/{name}/{path}'
            if not check_pdf(url):
                print('Check deployment or custom domain:',url)
                status = 'not-verified'
    elif r['has_pages']:
        status = 'existing'
    elif not args.apply:
        status = 'would-enable'
    else:
        path = f'repos/{owner}/{name}'
        current = api(path)
        if not eligible(current,name):
            status = 'skip-unavailable-or-ineligible'
        elif current['has_pages']:
            status = 'existing'
        else:
            guard(name)
            site = api(path+'/pages', {'source':{'branch':'main','path':'/'}})
            status = 'requested' if site else 'conflict-review'
            time.sleep(2)
    print(status,name,flush=True)
    counts[status] += 1
print(dict(counts),sum(len(pdfs[n]) for n in names),'catalogued PDFs')
if any(counts[k] for k in ('not-verified','conflict-review','skip-unavailable-or-ineligible')):
    raise SystemExit(1)
