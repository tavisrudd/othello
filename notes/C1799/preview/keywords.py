"""Keywords and subject codes of each paper, read from its own manuscript.

The first source that names any keywords supplies all of them:
1. the printed "Keywords." line of the manuscript,
2. the pdfkeywords of the manuscript,
3. the keywords of the repository's deposit (.zenodo.json), which a second
   manuscript in the same repository shares.
The codes come from the printed 2020 Mathematics Subject Classification line.
keyword-aliases.json merges spellings of one term, and nothing else.
"""
import json
from pathlib import Path
import re
import tomllib

PAPERS = Path(__file__).resolve().parents[3] / 'papers'
ALIASES = Path(__file__).with_name('keyword-aliases.json')
PDF = re.compile(r'github\.io/([\w.-]+)/([^)\s]+)\.pdf')
LINE = r'\\textbf\{%s\.?\}\s*(.+?)(?:\n\s*\n|\\par\b|\\end\{)'


def aliases():
    """Map each variant spelling to the one shown."""
    found = {}
    for shown, variants in json.loads(ALIASES.read_text(encoding='utf-8')).items():
        for variant in variants:
            if variant in found or variant == shown:
                raise ValueError(f'Check the keyword alias {variant}')
            found[variant] = shown
    if clash := found.keys() & set(found.values()):
        raise ValueError(f'Keyword aliases chain through {sorted(clash)}')
    return found


def plain(text):
    """A TeX keyword as Unicode text."""
    text = re.sub(r'\\[()]|\$', '', text).replace('--', '–').replace('~', ' ')
    text = re.sub(r'_\{?(\d)\}?', lambda m: chr(0x2080 + int(m[1])), text)
    text = ' '.join(text.split()).strip(' .')
    if re.search(r'[\\{}_^]', text):
        raise ValueError(f'Unreadable TeX in the keyword {text}')
    return text


def manuscript(folder, pdf):
    """The TeX file of a PDF, or the only document at the top of its repository."""
    if (folder / f'{pdf}.tex').is_file():
        return folder / f'{pdf}.tex'
    found = [p for p in sorted(folder.glob('*.tex')) if r'\documentclass' in p.read_text(encoding='utf-8')]
    if len(found) != 1:
        raise ValueError(f'Cannot tell which manuscript in {folder.name} makes {pdf}.pdf')
    return found[0]


def read(tex, deposit, merged):
    """The (keywords, codes, source) of one manuscript."""
    tex = re.sub(r'(?<!\\)%.*', '', tex)
    words, source = [], ''
    if match := re.search(LINE % 'Keywords', tex, re.S):
        words, source = match[1].split(';'), 'printed'
    elif match := re.search(r'pdfkeywords\s*=\s*\{([^{}]*)\}', tex):
        words, source = match[1].split(','), 'pdfkeywords'
    if not words and deposit:
        words, source = deposit, 'deposit'
    words = [merged.get(word, word) for word in map(plain, words) if word]
    line = re.search(LINE % '2020 Mathematics Subject Classification', tex, re.S)
    codes = re.findall(r'\b\d\d(?:[A-Z]\d\d|-\d\d|[A-Z]xx)\b', line[1]) if line else []
    return tuple(dict.fromkeys(words)), tuple(codes), source


def metadata(papers):
    """Map each alias of paper_routes.catalogue to read() of its manuscript."""
    rows = tomllib.loads((PAPERS / 'repositories.toml').read_text(encoding='utf-8'))['repository']
    folders = {row['name']: PAPERS.parent / row['source'] for row in rows}
    merged, found = aliases(), {}
    for alias, (_, _, link) in papers.items():
        repo, pdf = PDF.search(link).groups()
        deposit = folders[repo] / '.zenodo.json'
        listed = json.loads(deposit.read_text(encoding='utf-8')).get('keywords', []) if deposit.is_file() else []
        found[alias] = read(manuscript(folders[repo], pdf).read_text(encoding='utf-8'), listed, merged)
    return found
