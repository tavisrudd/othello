# /// script
# dependencies = ["pylatexenc==2.10"]
# ///
"""Resolve guide-local spellings against a built Reader, without a browser."""
import json
from pathlib import Path
import re

import paper_routes

HERE = Path(__file__).resolve().parent


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('Duplicate symbol or scope in guide map')
    return obj


def paper_symbols(alias):
    from reader_notation import glossary
    path = HERE.parent / alias / 'notation/symbols.tex'
    if not path.is_file():
        return []
    # The online Reader supplies the actual section and source captions.
    labels = {k: dict(kind='', number='') for k in re.findall(r'\{([^{}]+)\}', path.read_text())}
    return glossary(labels, [path])


def resolve(alias, titles, path):
    if not path.exists():
        return {}
    data = json.loads(path.read_text(), object_pairs_hook=unique)
    if data.get('titles') != titles:
        raise ValueError(f'{alias}: review changed plate order or titles in {path}')
    slug = paper_routes.current(data['slug'])
    reader = (HERE.parent/'summary/paper'/slug/'read/index.html').read_text()

    def script(name):
        return json.loads(re.search(r'<script [^>]*id="'+name+r'"[^>]*>(.*?)</script>', reader, re.S)[1])

    profile = script('sources').get('profile') or {}
    if profile.get('directory', '../conference-noise-metastability/') != '../'+alias+'/':
        raise ValueError(f'Wrong Reader for {alias}')
    published = script('notation')
    entries = paper_symbols(alias)
    def content(e):
        return {k:v for k,v in e.items() if k not in ('origin','frame')}
    if list(map(content, entries)) != list(map(content, published)):
        raise ValueError(f'{alias}: Reader is stale relative to notation/symbols.tex')
    for entry, reader_entry in zip(entries, published):
        entry.update(origin=reader_entry['origin'],frame=reader_entry['frame'])
    result = {}
    for scope, bindings in data['plates'].items():
        if not re.fullmatch(r'[1-9]\d*(?:\.[12](?:\.[1-9]\d*)?)?', scope) or int(scope.split('.')[0]) > len(titles):
            raise ValueError(f'Bad plate or column {scope}')
        result[scope] = {}
        for form, target in bindings.items():
            if not form.strip():
                raise ValueError('Empty guide spelling')
            if isinstance(target, list):
                section, spelling = target
                matches = [e for e in entries if e['scope']==section and spelling in e['forms']]
                if len(matches)!=1:
                    raise ValueError(f'{alias} {scope} {form}: expected one definition of {target}')
                entry = dict(matches[0], spelling=spelling)
                if 'id="'+entry['source']+'"' not in reader:
                    raise ValueError(f"Unresolved Reader target {entry['source']}")
            else:
                entry = dict(title=target['title'], meaning=target['meaning'])
            result[scope][form] = entry
    return dict(slug=slug, macros=profile.get('macros', {}), plates=result)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bundles', nargs='+', type=Path)
    for folder in parser.parse_args().bundles:
        bundle = json.loads((folder/'guide.json').read_text())
        alias = bundle['alias']
        source = HERE.parents[1]/bundle['guide_source']
        if source.suffix == '.tex':
            import guide_tex
            raw = guide_tex.expand(source,source.parent).encode()
        else:
            raw = source.read_bytes()
        from hashlib import sha256
        if sha256(raw).hexdigest() != bundle['source_sha256']:
            raise SystemExit(f'{alias}: source changed since conversion')
        notation = resolve(alias,[p['title'] for p in bundle['plates']],source.with_name('notation.json'))
        if not notation or notation != bundle.get('notation'):
            raise SystemExit(f'{alias}: missing or stale guide definitions')
        entries = [e for bindings in notation['plates'].values() for e in bindings.values()]
        linked = sum('source' in e for e in entries)
        print(f'{alias}: {linked} Reader bindings, {len(entries)-linked} guide-only bindings')
