"""Check the generated site using each page's actual base URL."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import json
from urllib.request import Request, urlopen
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit

from check_lists import guide_errors, keyword_errors, list_errors
from records import Catalogue, keywords, paper_routes

root = Path(sys.argv[1]).resolve()
base = 'https://localhost/math-papers-summary/'
urls = set()


class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.url = urljoin(base, str(path.relative_to(root)))
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ('href', 'src'):
                continue
            assert 'github.io/math-papers-summary/' not in value
            url = urljoin(self.url, value)
            if tag == 'base':
                self.url = url
            if urlsplit(url).hostname == 'localhost':
                urls.add(urlsplit(url).path)
                target = root.parent / unquote(urlsplit(url).path.lstrip('/'))
                if target.is_dir():
                    target /= 'index.html'
                assert target.is_file(), (self.url, value)


papers = Path(__file__).resolve().parents[3]/'papers'
records = Catalogue.load(papers/'summary')
routes = paper_routes.catalogue((papers/'summary/ABSTRACTS.md').read_text())
aliases = json.loads(keywords.ALIASES.read_text())
if errors := [*list_errors(root, records), *guide_errors(root, records),
              *keyword_errors(root, routes, papers, aliases)]:
    raise SystemExit('Paper lists disagree:\n' + '\n'.join(errors[:10]))
print(f'{len(records.fields)} fields and {len(records.series)} series list the same papers on both pages, and Visual Guides uses the same fields')
print('The keywords on every paper page and in the search data match the manuscripts')

pages = list(root.rglob('index.html'))
for path in pages:
    Links(path)
print(f'{len(pages)} pages passed local link checks')

if len(sys.argv) > 2:
    def probe(path):
        request = Request(f'http://127.0.0.1:{int(sys.argv[2])}{path}', method='HEAD')
        with urlopen(request, timeout=10) as response:
            assert response.status == 200, path

    with ThreadPoolExecutor(4) as workers:
        list(workers.map(probe, sorted(urls)))
    print(f'{len(urls)} local URLs responded successfully')
