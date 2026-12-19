"""Paths of the paper pages on the portfolio site, and the former title paths.

A page lives at paper/<alias>/. The alias is the repository name. A further
manuscript in the same repository uses its own PDF name. Published aliases are
permanent. If one must change, add the old alias to paper-redirects.json.
"""
from html import escape, unescape
import json
from pathlib import Path
import re

SUMMARY = Path(__file__).resolve().parents[1] / 'summary'
MOVED = json.loads((SUMMARY / 'paper-redirects.json').read_text())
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
    return count
