"""Paths of the paper pages on the portfolio site, and the former title paths.

A page lives at paper/<alias>/. The alias is the repository name. A further
manuscript in the same repository uses its own PDF name. Published aliases are
permanent. If one must change, add the old alias to paper-redirects.json.
Former subject/<slug>/ pages forward through subject-redirects.json.

ABSTRACTS.md assigns each paper to one discipline, its home field. series.json
lists the series, which repeat papers in reading order. cross-listings.json maps
an alias to at most two further disciplines, where the paper is a guest.
"""
from html import escape, unescape
import json
from pathlib import Path
import re

SUMMARY = Path(__file__).resolve().parents[1] / 'summary'
MOVED = json.loads((SUMMARY / 'paper-redirects.json').read_text())
MOVED_SUBJECTS = json.loads((SUMMARY / 'subject-redirects.json').read_text())
PDF = re.compile(r'\[PDF\]\(https://tavisrudd\.github\.io/([\w.-]+)/([^)\s]+)\.pdf\)')
ALIAS = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*')
MARK = '<meta name="paper-moved" content="'


def aliases(entries):
    """Map (title, catalogue text) pairs to aliases, in catalogue order."""
    found, repos = {}, set()
    for title, text in entries:
        link = PDF.search(text)
        if not link:
            raise ValueError(f'No Pages PDF link for {title}')
        repo, stem = link.groups()
        # The first manuscript listed for a repository takes its name.
        alias = repo if repo not in repos else Path(stem).name.lower().replace('_', '-')
        repos.add(repo)
        if not ALIAS.fullmatch(alias) or alias in found.values() or alias in MOVED:
            raise ValueError(f'Check the alias {alias} for {title}')
        found[title] = alias
    return found


def catalogue(source):
    """Map each alias to its (title, discipline, PDF link), in catalogue order."""
    entries, subject = [], None
    for block in re.split(r'(?m)^(?=#{2,4} )', source)[1:]:
        head, text = block.split('\n', 1)
        level, title = head.split(' ', 1)
        if level == '##':
            subject = title
        else:
            title = title.replace('*(companion)*', '(companion)')
            entries.append((title, subject, text))
    found = aliases([(title, text) for title, _, text in entries])
    if len(found) != len(entries):
        raise ValueError('Two catalogue entries share a title')
    return {found[title]: (title, subject, PDF.search(text)[0]) for title, subject, text in entries}


def numeral(n):
    parts = ''
    for value, sign in ((10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        parts += sign * (n // value)
        n %= value
    return parts


def series(papers):
    """Read series.json and check it against the catalogue aliases."""
    found = json.loads((SUMMARY / 'series.json').read_text())
    for entry in found:
        listed = entry['papers']
        if not ALIAS.fullmatch(entry['slug']) or not listed or len(set(listed)) != len(listed):
            raise ValueError(f'Check the series {entry["title"]}')
        if unknown := set(listed) - set(papers):
            raise ValueError(f'Series {entry["title"]} lists unknown papers {sorted(unknown)}')
    if len({entry['slug'] for entry in found}) != len(found):
        raise ValueError('Two series share a slug')
    return found


def cross_listing_errors(found, papers):
    """Check {alias: [discipline, ...]} against the catalogue."""
    names = {subject for _, subject, _ in papers.values()}
    for alias, fields in found.items():
        if alias not in papers:
            yield f'Cross-listing of unknown paper {alias}'
            continue
        if not 1 <= len(fields) <= 2 or len(set(fields)) != len(fields):
            yield f'Cross-listing of {alias} needs one or two distinct fields'
        for field in fields:
            if field not in names:
                yield f'Cross-listing of {alias} in unknown field {field}'
            elif field == papers[alias][1]:
                yield f'Cross-listing of {alias} repeats its home field {field}'


def cross_listings(papers):
    """Map each cross-listed alias to the disciplines beside its home field."""
    found = json.loads((SUMMARY / 'cross-listings.json').read_text())
    if errors := list(cross_listing_errors(found, papers)):
        raise ValueError('; '.join(errors))
    return found


def guests(papers, listings):
    """Map each discipline to the aliases of its guests, in catalogue order."""
    found = {}
    for alias in papers:
        for field in listings.get(alias, ()):
            found.setdefault(field, []).append(alias)
    return found


def current(slug):
    """The present alias for a path that may predate the aliases."""
    return MOVED.get(slug, slug)


def pages(folder, pattern):
    """Paper pages matching pattern below folder, without the redirects."""
    depth = len(Path(pattern).parts)
    return [p for p in sorted(folder.glob(pattern))
            if p.relative_to(folder).parts[-depth] not in MOVED]


def stub(target, title):
    """Forward at once, keeping the query and the theorem fragment."""
    target, title = escape(target), escape(title)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{title} · Tavis Rudd</title>
{MARK}{target}">
<link rel="canonical" href="{target}">
<script>location.replace(new URL("{target}",location.href).pathname+location.search+location.hash)</script>
<noscript><meta http-equiv="refresh" content="0;url={target}"></noscript>
</head>
<body><p>This page has moved to <a href="{target}">{title}</a>.</p></body></html>
'''


def redirects(site):
    """Write a forwarding page for each former path with a present counterpart."""
    count = 0
    for old, alias in MOVED.items():
        if not (site/'paper'/alias/'index.html').is_file():
            raise ValueError(f'Redirect {old} has no destination {alias}')
        title = re.search(r'<title>(.*?) · Tavis Rudd</title>',
                          (site/'paper'/alias/'index.html').read_text())[1]
        for sub, up in (('', '../'), ('read/', '../../'), ('proof/', '../../')):
            if not (site/'paper'/alias/sub/'index.html').is_file():
                continue
            folder = site/'paper'/old/sub
            folder.mkdir(parents=True, exist_ok=True)
            (folder/'index.html').write_text(stub(f'{up}{alias}/{sub}', unescape(title)))
            count += 1
    for old, target in MOVED_SUBJECTS.items():
        page, folder = site/target/'index.html', site/'subject'/old
        if not page.is_file() or (folder/'index.html').exists():
            raise ValueError(f'Check the subject redirect {old} to {target}')
        title = re.search(r'<title>(.*?) · Tavis Rudd</title>', page.read_text())[1]
        folder.mkdir(parents=True)
        (folder/'index.html').write_text(stub(f'../../{target}/', unescape(title)))
        count += 1
    return count
