# /// script
# dependencies = ["markdown-it-py==4.3.0", "selenium==4.53.0", "pypdf==6.6.2"]
# ///
"""Firefox check for local CommonMark excerpts, with responsive README image sizing.

From the repository root, run
rev=github:NixOS/nixpkgs/624af665418d3c65d544145b4d34ad696439570e
nix shell "$rev#firefox" "$rev#geckodriver" --command uv run --script notes/C1780/check_navigation.py
"""
from pathlib import Path
from shutil import copytree, which
from tempfile import TemporaryDirectory

from markdown_it import MarkdownIt
from pypdf import PdfReader
from selenium import webdriver
from selenium.webdriver.firefox.service import Service

PAPERS = Path(__file__).resolve().parents[2] / "papers"
GUIDES = [
    ("icosahedral-cubic-pencil", "visual_proof", "proof"),
    ("summary", "guides/clebsch-series", "clebsch"),
]


def fixture(tmp, alias, path):
    root = PAPERS / alias
    md = (root / "README.md").read_text()
    start = md.rindex("[![", 0, md.index(f"]({path}/pages/page-1.png)"))
    end = md.index("</details>", start) + len("</details>")
    html = MarkdownIt("commonmark").render(md[start:end])
    count = len(PdfReader(root / path / "guide.pdf").pages)
    images = root / path / "pages"
    assert {p.name for p in images.glob("*.png")} == {f"page-{i}.png" for i in range(1, count+1)}
    copytree(images, tmp / path / "pages")
    (tmp / "guide.html").write_text(
        '<!doctype html><meta charset="utf-8"><style>img{max-width:100%}</style>' + html
    )
    return count


def verify(driver, tmp, alias, path, prefix, count, width):
    slug = "math-papers-summary" if alias == "summary" else alias
    pdf = f"https://tavisrudd.github.io/{slug}/{path}/guide.pdf"
    host = tmp / "host.html"
    host.write_text(f'<iframe width="{width}" height="800" src="guide.html"></iframe>')
    driver.get(host.as_uri())
    driver.switch_to.frame(0)
    js = driver.execute_script
    assert js("return innerWidth") == width
    summary = driver.find_element("css selector", "details > summary")
    assert f"all {count-1} plates" in summary.text
    assert not js("return document.querySelector('details').open")
    links = driver.find_elements("css selector", "details a[href^='#']")
    assert len(links) == count-1
    for opened in (False, True):
        if opened:
            summary.click()
        assert js("return document.querySelector('details').open") == opened
        assert js("return document.documentElement.scrollWidth <= innerWidth")
        images = js("""
            return [...document.images].filter(i => i.clientWidth && !i.closest("details:not([open])")).map(i => [
                i.getAttribute('src'), i.parentElement.href, i.alt, i.naturalWidth,
                i.getBoundingClientRect().right <= document.documentElement.clientWidth
            ])
        """)
        pages = list(range(1, count+1)) + (list(range(2, count+1)) if opened else [])
        assert len(images) == len(pages), len(images)
        for (src, href, alt, loaded, fits), n in zip(images, pages):
            assert src == f"{path}/pages/page-{n}.png", src
            assert href == pdf + (f"#page={n}" if n > 1 else ""), href
            assert alt.strip() and loaded and fits, src
    for link in links:
        assert link.get_dom_attribute("href") == f"#user-content-{prefix}-thumbnails"
        link.click()
        assert js("return document.images[1].getBoundingClientRect().top < 60 && "
                  "document.images[1].getBoundingClientRect().bottom > 0")
    summary.click()
    assert not js("return document.querySelector('details').open")
    driver.switch_to.default_content()
    print(f"PASS {alias}, {width}px, {count} pages")


if __name__ == "__main__":
    opts = webdriver.FirefoxOptions()
    opts.add_argument("-headless")
    opts.binary_location = which("firefox")
    opts.set_preference("network.dns.disablePrefetch", True)
    with webdriver.Firefox(options=opts, service=Service(which("geckodriver"))) as browser:
        browser.set_window_size(1340, 980)
        for args in GUIDES:
            with TemporaryDirectory() as work:
                count = fixture(Path(work), *args[:2])
                for size in (1250, 375):
                    verify(browser, Path(work), *args, count, size)
