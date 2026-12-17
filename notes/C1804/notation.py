"""Read scoped metadata without executing the TeX file."""
from pathlib import Path
from pylatexenc.latexwalker import LatexWalker
import re


def aliases(text):
    """Split spellings at top-level commas, keeping indices such as {i,j}."""
    start = depth = 0
    for i, char in enumerate(text):
        if char in '{([':
            depth += 1
        elif char in '})]':
            depth -= 1
        elif char == ',' and depth == 0:
            yield text[start:i].strip()
            start = i + 1
    yield text[start:].strip()


def glossary(labels, files=('opening.tex', 'symbols.tex', 'later.tex', 'geometry.tex',
                            'middle-extra.tex', 'six-extra.tex', 'estimates.tex')):
    labels = {**labels, 'paper-start': dict(kind='abstract',number='')}
    text = '\n'.join(Path(__file__).with_name(name).read_text()
                     for name in files)
    walker = LatexWalker(text, tolerant_parsing=False)
    records = {}
    spellings = set()

    def label(key):
        ref = labels[key]
        return (ref['kind'].title()+' '+ref['number']).strip()

    pos = 0
    while pos < len(text):
        item = re.compile(r'\s+|%[^\n]*|\\Reader(?:Symbol|Alias|Use)\b').match(text, pos)
        if not item:
            raise ValueError(f'Unexpected notation metadata at offset {pos}')
        pos = item.end()
        if not item[0].startswith('\\'):
            continue
        alias = item[0] == r'\ReaderAlias'
        reuse = item[0] == r'\ReaderUse'
        args = []
        for _ in range(3 if alias or reuse else 7):
            _, start, length = walker.get_latex_braced_group(pos)
            args.append(text[start+1:start+length-1])
            pos = start+length
        scope, symbol, *fields = args
        if scope not in labels:
            raise ValueError(f'Unknown notation scope {scope}')
        if reuse:
            # Explicit opt-in only. Keep the source link and copy aliases so that
            # adding a local spelling cannot modify the original definition.
            old_scope, symbol = symbol, fields[0]
            original = records[old_scope, symbol]
            forms = original['forms']
            record = dict(original, forms=[], scope=scope, frame=label(scope))
            records[scope, symbol] = record
        elif alias:
            record = records[scope, symbol]
            forms = aliases(fields[0])
        else:
            title, kind, meaning, limits, source = fields
            if source not in labels:
                raise ValueError(f'Unknown notation source {source}')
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
