"""Read scoped metadata without executing the TeX file."""
from pathlib import Path
from pylatexenc.latexwalker import LatexWalker
import re


def glossary(labels):
    labels = {**labels, 'paper-start': dict(kind='abstract',number='')}
    text = '\n'.join(Path(__file__).with_name(name).read_text()
                     for name in ('opening.tex', 'symbols.tex', 'later.tex'))
    walker = LatexWalker(text, tolerant_parsing=False)
    records = {}
    spellings = set()
    pos = 0
    while pos < len(text):
        item = re.compile(r'\s+|%[^\n]*|\\Reader(?:Symbol|Alias)\b').match(text, pos)
        if not item:
            raise ValueError(f'Unexpected notation metadata at offset {pos}')
        pos = item.end()
        if not item[0].startswith('\\'):
            continue
        alias = item[0] == r'\ReaderAlias'
        args = []
        for _ in range(3 if alias else 7):
            _, start, length = walker.get_latex_braced_group(pos)
            args.append(text[start+1:start+length-1])
            pos = start+length
        scope, symbol, *fields = args
        if scope not in labels:
            raise ValueError(f'Unknown notation scope {scope}')
        if alias:
            record = records[scope, symbol]
            forms = fields[0].split(',')
        else:
            title, kind, meaning, limits, source = fields
            if source not in labels:
                raise ValueError(f'Unknown notation source {source}')
            def label(key):
                ref = labels[key]
                return (ref['kind'].title()+' '+ref['number']).strip()
            record = dict(scope=scope, frame=label(scope), forms=[], title=title,
                          kind=kind, meaning=meaning, limits=limits, source=source,
                          origin=label(source))
            records[scope, symbol] = record
            forms = [symbol]
        for form in forms:
            if not form or (scope, form) in spellings:
                raise ValueError(f'Invalid or duplicate spelling {form} in {scope}')
            record['forms'].append(form)
            spellings.add((scope,form))
    return list(records.values())
