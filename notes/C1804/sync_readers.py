"""Audit the paper → reader → local portfolio mirror chain. No writes to those trees."""
import argparse
from functools import cache
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'papers/scripts'))
import paper_routes
PAPERS = HERE.parents[1] / 'papers'
SITE = PAPERS / 'summary'
MIRRORS = Path.home() / 'src/math-papers'
PORTFOLIO = MIRRORS / 'math-papers-summary'
BASELINE = HERE / 'reader_sources.json'
# Authority alias, reader flag, main TeX stem, published PDF stem (if different).
READERS = {
    'cycle-power-cusps': ('--cycle', 'main', None),
    'conference-noise-metastability': ('', 'main', None),
    'cubic-stabilization-m1': ('--m1', 'cubic_stabilization_m1', 'irrationality_after_one_stabilization'),
    'compositional-recovery': ('--recovery', 'compositional_recovery', None),
    'ame_lu': ('--ame', 'main', 'ame-lu'),
    'chordal-conference-reconstruction': ('--chordal', 'chordal_conference_reconstruction', None),
    'clebsch-rigidity': ('--rigidity', 'clebsch_rigidity', None),
    'q13-passant-code': ('--q13', 'passant_code_q13', None),
    'icosahedral-cubic-pencil': ('--pencil', 'icosahedral_cubic_pencil', None),
    'clebsch-passages': ('--passages', 'clebsch_passages', None),
    'clebsch-factorization': ('--factorization', 'clebsch_factorization', None),
    'skewness-k3': ('--skewness', 'main', None),
    'kuramoto-split-square-barrier': ('--barrier', 'main', None),
}
LINK = re.compile(r'https://github.com/tavisrudd/([^/]+)/blob/([0-9a-f]{40})/(.+\.lean)#L(\d+)(?:-L(\d+))?')


# These guides use paper-specific filenames and share a manuscript adapter.
BATCH_GUIDES = {
    'balanced-trace-decoding': 'matchings.pdf',
    'ordered-allocation-tests': 'walk.pdf',
    'edit-robust-summaries': 'grid-guide.pdf',
    'surviving-block-loss': 'width.pdf',
    'attention-subset-cost': 'support.pdf',
    'projective-block-recovery': 'access.pdf',
    'ordered-reconstruction': 'ordered.pdf',
    'channel-information-profiles': 'guide.pdf',
    'radial-moment-inversion': 'radial.pdf',
    'repair-prices': 'repair_guide.pdf',
    'structural-balance-almost-every-start': 'guide.pdf',
}


BATCH_STEMS = {'repair-prices': 'repair_prices'}
READERS.update({alias: ('--batch', BATCH_STEMS.get(alias, 'main'), None)
                for alias in BATCH_GUIDES})


def build_command(alias, site):
    flag = READERS[alias][0]
    command = ['uv', 'run', '--no-project', str(HERE/'build.py'), str(site)]
    if flag:
        command.append(flag)
    if flag == '--batch':
        command.append(alias)
    return command


def git(repo, *args):
    return subprocess.check_output(['git','--no-lazy-fetch','-C',repo,*args],stderr=subprocess.PIPE)


def digest(data):
    return sha256(data).hexdigest()


def batch_sources(root, stem):
    """Follow literal, same-directory inputs, including nested sections."""
    pending = [stem + '.tex']
    files = set()
    while pending:
        name = pending.pop()
        if name in files:
            continue
        path = root / name
        if path.is_symlink() or path.resolve().parent != root.resolve():
            raise ValueError(f'Unexpected source path {path}')
        files.add(name)
        text = re.sub(r'(?m)(?<!\\)%.*', '', path.read_text())
        for part in re.findall(r'\\(?:input|include)\s*\{([^{}]+)\}', text):
            if not re.fullmatch(r'[\w-]+(?:\.tex)?', part):
                raise ValueError(f'Unsupported Reader input {part!r}')
            pending.append(part.removesuffix('.tex') + '.tex')
    return files


def inputs(alias, root):
    flag, stem, pdf = READERS[alias]
    paths = {stem+'.tex', (pdf or stem)+'.pdf', 'visual_proof/'+(
        BATCH_GUIDES[alias] if flag=='--batch' else
        'skewness_visual_proof.pdf' if flag=='--skewness' else
        'guide.pdf' if flag else 'noise_visual_proof.pdf')}
    if flag=='--batch':
        paths.update(('README.md', 'notation/symbols.tex'))
        paths.update(batch_sources(root, stem))
    if flag=='--skewness':
        paths.update(p.name for p in root.glob('*.tex'))
        paths.update(('README.md','verification/evidence.json','verification/bound.json','verification/bound.py'))
    if flag in ('','--m1','--recovery'):
        paths.update(('lean/verification/claims.json','verification/dependency-graph.dot',
                      'verification/imported-sources.json','formal-annotations.tex'))
        paths.add('verification/formal-boundary.json' if flag=='--recovery' else 'verification/evidence.json')
    if not flag:
        paths.add('body.tex')
    if flag=='--rigidity':
        paths.add('FORMAL_COMPANION.json')
    if flag in ('--q13','--pencil','--passages','--factorization'):
        # The build compares the rendered disclosure with README.md and reads the plate captions from it.
        paths.add('README.md')
    if flag=='--cycle':
        paths.update(('disclosure.tex','README.md'))
    if flag=='--barrier':
        # The manuscript includes the disclosure. The build compares it with the README.
        paths.update(('disclosure.tex', 'README.md'))
    if flag in ('--recovery','--ame'):
        paths.add('refs.bib')
    for pattern in ('notation/*.tex','sections/*.tex','frontmatter/*.tex','figures/*.tex','figures/*.pdf'):
        paths.update(str(p.relative_to(root)) for p in root.glob(pattern))
    paths.update(str(p.relative_to(root)) for p in root.glob('visual_proof/pages/page-*.png'))
    return paths


def payload(path):
    return json.loads(path.read_text().split('id="sources" type="application/json">',1)[1].split('</script>',1)[0])


def catalogue(site):
    found = {}
    for file in paper_routes.pages(site/'paper', '*/read/index.html'):
        profile = payload(file)['profile']
        name = profile['directory'].strip('./') if profile else 'conference-noise-metastability'
        alias = 'ame_lu' if name=='ame-lu' else name
        if alias in found:
            raise ValueError(f'Duplicate reader for {alias}')
        found[alias] = file.parents[1].relative_to(site)
    return found


@cache
def blob(repo, commit, path):
    return git(repo,'show',f'{commit}:{path}')


def plain(tokens):
    return ''.join(part if isinstance(part,str) else part[1] for part in tokens)


def formal(data, mirror):
    pins = {}
    modules = set()
    public = {}
    total = 0
    for claim in data['claims'].values():
        for decl in claim['declarations']:
            match = LINK.fullmatch(decl['url'])
            if not match:
                raise ValueError('Unrecognized declaration link for '+decl['name'])
            project, commit, path, first, last = match.groups()
            if project not in ('finitegeom',mirror.name) or '..' in Path(path).parts:
                raise ValueError('Unexpected Lean source '+project)
            repo = Path.home()/'src/lean/finitegeom' if project=='finitegeom' else mirror
            pinned = blob(repo,commit,path)
            key = project+'/'+path
            if pins.setdefault(project,commit)!=commit:
                raise ValueError('Multiple source commits for '+project)
            if project==mirror.name:
                modules.add(path)
                if (repo/path).read_bytes()!=pinned:
                    raise ValueError('Current Lean source differs from link '+key)
            else:
                public[path] = pinned
            lines = pinned.decode().splitlines()
            start = int(first)-1
            signature = plain(decl['signature']).strip()
            proof = plain(decl['proof']).strip()
            # Compare verbatim apart from whitespace at the statement/proof split.
            excerpt = '\n'.join(lines[start:int(last) if last else None])
            if start<0 or not excerpt.startswith(signature) or not proof:
                raise ValueError('Check signature at '+decl['url'])
            rest = excerpt[len(signature):].lstrip()
            if not rest.startswith(':=') or not rest[2:].lstrip().startswith(proof):
                raise ValueError('Check proof at '+decl['url'])
            total += 1
    for path,pinned in public.items():
        authority = PAPERS.parent/'lean'/path
        if not authority.is_file() or authority.read_bytes()!=pinned:
            print('  NOTE finitegeom pin differs from local Lean:',path)
    return pins, modules, total


def outputs(root):
    return {str(p.relative_to(root)):digest(p.read_bytes()) for sub in ('read','proof','interactive')
            for p in (root/sub).rglob('*') if p.is_file()}


def audit(alias, route):
    mirror = MIRRORS / ('ame-lu' if alias=='ame_lu' else alias)
    root = PAPERS / alias
    revision = git(mirror,'rev-parse','HEAD').decode().strip()
    data = payload(SITE/route/'read/index.html')
    pins, modules, total = formal(data,mirror)
    files = inputs(alias,root) | inputs(alias,mirror) | modules
    hashes = {}
    for rel in sorted(files):
        released = blob(mirror,revision,rel)
        if released!=(mirror/rel).read_bytes():
            raise ValueError('Uncommitted mirror input '+rel)
        if released!=(root/rel).read_bytes():
            raise ValueError('Authority differs from standalone paper at '+rel)
        hashes[rel] = digest(released)
    out = outputs(SITE/route)
    if out!=outputs(PORTFOLIO/route) or (SITE/route/'index.html').read_bytes()!=(PORTFOLIO/route/'index.html').read_bytes():
        raise ValueError('Summary and local portfolio mirror differ')
    if revision!=git(mirror,'rev-parse','HEAD').decode().strip():
        raise ValueError('Paper revision changed while reading')
    if git(mirror,'status','--porcelain','--',*sorted(files)):
        raise ValueError('Standalone inputs have local changes')
    if git(root,'status','--porcelain','--',*sorted(files)):
        raise ValueError('Authoritative inputs have local changes')
    return dict(revision=revision,lean=pins,inputs=hashes,outputs=out),total


def rebuild(chosen):
    """Use the real generator in a scratch site. Never invoke --install."""
    with tempfile.TemporaryDirectory() as tmp:
        site = Path(tmp)/'math-papers-summary'
        shutil.copytree(SITE/'assets',site/'assets')
        for page in paper_routes.pages(SITE/'paper', '*/index.html'):
            target = site/page.relative_to(SITE)
            target.parent.mkdir(parents=True)
            shutil.copyfile(page,target)
        for alias,route in chosen.items():
            command = build_command(alias, site)
            result = subprocess.run(command,text=True,capture_output=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
            if result.returncode:
                raise ValueError(alias+' build failed: '+result.stderr.strip().splitlines()[-1][:230])
            actual,expected = outputs(site/route),outputs(SITE/route)
            different = [k for k in sorted(actual.keys()|expected.keys()) if actual.get(k)!=expected.get(k)]
            if different:
                raise ValueError(alias+' stale generated files: '+', '.join(different[:6]))
            print('REBUILT',alias)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--paper', choices=READERS, help='Check one authority alias')
    parser.add_argument('--rebuild',action='store_true',help='Compare a fresh scratch build, requires uv, Pandoc and BibTeX')
    parser.add_argument('--candidate',type=Path,help='Write a new comparison file after a full clean rebuild, never replace a baseline')
    parser.add_argument('--browser',action='store_true',help='Also run Chromium tests on all readers')
    args = parser.parse_args()
    if args.candidate and (args.paper or not args.rebuild or args.candidate.resolve()==BASELINE):
        parser.error('Use --candidate NEW_FILE with --rebuild and all readers')
    routes = catalogue(SITE)
    if routes.keys()!=READERS.keys():
        raise ValueError('Reader inventory differs: '+str(routes.keys() ^ READERS.keys()))
    old = json.loads(BASELINE.read_text()) if BASELINE.exists() else {}
    chosen = {k:routes[k] for k in READERS if not args.paper or args.paper==k}
    current = {}
    changed = False
    for alias,route in chosen.items():
        try:
            record,total = audit(alias,route)
        except (ValueError,KeyError,OSError,subprocess.CalledProcessError) as exc:
            print('CHECK',alias,str(exc)[:230])
            continue
        current[alias] = record
        prior = old.get(alias,{})
        changed |= prior!=record
        print('MATCH' if prior==record else 'REVIEW',alias,record['revision'][:12],
              len(record['inputs']),'inputs,',total,'Lean excerpts')
        if prior and prior!=record:
            for k in ('inputs','outputs','lean'):
                a,b = prior[k],record[k]
                delta = sorted(p for p in a.keys()|b.keys() if a.get(p)!=b.get(p))
                if delta:
                    print(' ',k,len(delta),', '.join(delta[:4]))
            if prior['revision']!=record['revision']:
                print('  previous paper commit',prior['revision'][:12])
    if len(current)!=len(chosen):
        return 1
    if not args.paper and old and old.keys()!=current.keys():
        changed = True
        print('REVIEW baseline inventory',sorted(old.keys() ^ current.keys()))
    if args.rebuild:
        rebuild(chosen)
    checks = [sys.executable,str(HERE/'check_readers.py'),str(SITE)]
    if args.browser:
        checks.append('--browser')
    if subprocess.run(checks).returncode:
        return 1
    if args.candidate:
        for alias,route in chosen.items():
            if audit(alias,route)[0]!=current[alias]:
                raise ValueError('Sources changed during the rebuild for '+alias)
        with args.candidate.open('x') as f:
            json.dump(current,f,indent=2,sort_keys=True)
            f.write('\n')
        print('Candidate written for review',args.candidate)
    return 2 if changed else 0


if __name__=='__main__':
    try:
        sys.exit(main())
    except (ValueError,OSError,KeyError,IndexError) as error:
        sys.exit(str(error)[:320])
