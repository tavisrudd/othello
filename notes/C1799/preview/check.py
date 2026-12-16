"""Check the generated site using each page's actual base URL."""
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit

root = Path(sys.argv[1]).resolve()
base = 'https://localhost/math-papers-summary/'


class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.url = urljoin(base, str(path.relative_to(root)))
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ('href', 'src'):
                continue
            url = urljoin(self.url, value)
            if tag == 'base':
                self.url = url
            if urlsplit(url).hostname == 'localhost':
                assert url.startswith(base), url
                target = root / unquote(urlsplit(url).path.removeprefix('/math-papers-summary/'))
                if target.is_dir():
                    target /= 'index.html'
                assert target.is_file(), (self.url, value)


pages = list(root.rglob('index.html'))
for path in pages:
    Links(path)
print(f'{len(pages)} pages passed local link checks')
