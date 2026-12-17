"""Resolve guide-local spellings against a built Reader, without a browser."""
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('Duplicate symbol or scope in guide map')
    return obj


def resolve(alias, pages):
    path = HERE/'guide_web/maps'/f'{alias}.json'
    if not path.exists():
        return {}
    data = json.loads(path.read_text(), object_pairs_hook=unique)
    slug = data['slug']
    reader = (HERE.parent/'summary/paper'/slug/'read/index.html').read_text()

    def script(name):
        return json.loads(re.search(r'<script [^>]*id="'+name+r'"[^>]*>(.*?)</script>', reader, re.S)[1])

    profile = script('sources').get('profile') or {}
    if profile.get('directory', '../conference-noise-metastability/') != '../'+alias+'/':
        raise ValueError(f'Wrong Reader for {alias}')
    entries = script('notation')
    result = {}
    for scope, bindings in data['plates'].items():
        if not re.fullmatch(r'[1-9]\d*(?:\.[12])?', scope) or int(scope.split('.')[0]) > pages:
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
        notation = resolve(alias, len(bundle['plates']))
        if not notation or notation != bundle.get('notation'):
            raise SystemExit(f'{alias}: missing or stale guide definitions')
        entries = [e for bindings in notation['plates'].values() for e in bindings.values()]
        linked = sum('source' in e for e in entries)
        print(f'{alias}: {linked} Reader bindings, {len(entries)-linked} guide-only bindings')
