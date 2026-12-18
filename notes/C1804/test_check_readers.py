"""Run against a staged summary with python3 notes/C1804/test_check_readers.py SITE."""
import argparse
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
from shutil import copyfile
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urljoin, urlsplit

from check_readers import BASE, Page, check


ACCESS = 'two-batch-recovery-of-projective-line-records-at-the-unique-decoding-radius'
LOSS = 'minimum-cost-spanning-families-resilient-to-one-subspace-loss'
BARRIER = 'the-energy-barrier-to-synchrony-in-a-split-square-of-kuramoto-oscillators'


def replace_once(source, old, new):
    if source.count(old) != 1 or old == new:
        raise AssertionError(f'Invalid mutation target {old}')
    return source.replace(old, new)


def section_cases(source):
    bar, = re.findall(r'<div class="jumpbar">Proof in .*?</div>', source)
    first, second = re.findall(r'<a data-passage [^>]+>[^<]+</a>', bar)
    yield 'missing section route', replace_once(source, bar, '')
    yield 'missing second section', replace_once(source, ' · ' + second, '')
    yield 'reordered sections', replace_once(source, first + ' · ' + second, second + ' · ' + first)
    # Preserve the exact href inventory and its order, but put the links on Lemma 3.1.
    heading, = re.findall(r'<div class="statement" id="lem:plane"[^>]*><h3>.*?</h3>', source)
    moved = replace_once(source, bar, '')
    yield 'wrong section owner', replace_once(moved, heading, heading + bar)
    yield 'wrong existing destination', replace_once(source, second, second.replace('#sec:limits', '#sec:lift'))


def width_cases(source):
    first = '<div class="written" id="proof-thm:width" data-for="thm:width" data-part="1">'
    second = '<div class="written" id="proof-eq:paired" data-for="thm:width" data-part="2">'
    yield 'wrong second proof owner', replace_once(source, second, second.replace('data-for="thm:width"', 'data-for="lem:support"'))
    yield 'duplicate part number', replace_once(source, second, second.replace('data-part="2"', 'data-part="1"'))
    yield 'missing first part number', replace_once(source, first, first.replace(' data-part="1"', ''))
    # Each anchor retains its correct owner and part. Only document order changes.
    swapped = replace_once(source, first, '@@FIRST_PROOF@@')
    swapped = replace_once(swapped, second, first)
    yield 'reversed proof anchors', replace_once(swapped, '@@FIRST_PROOF@@', second)


def ordinary_cases(source):
    # Keep the ID so this cannot fail just because of a dangling cross-reference.
    marker = 'class="written" id="proof-thm:barrier"'
    yield 'missing ordinary proof', replace_once(source, marker, 'class="prose" id="proof-thm:barrier"')


def run(stage, root, slug, cases):
    folder = Path('paper') / slug
    reader = root / folder / 'read/index.html'
    files = set()
    for kind in ('read', 'proof'):
        page = folder / kind / 'index.html'
        files.add(page)
        for link in Page(stage / page).files:
            url = urlsplit(urljoin(BASE, link))
            if url.netloc or not url.path.startswith(BASE):
                raise ValueError(f'Nonlocal asset {link}')
            files.add(Path(unquote(url.path.removeprefix(BASE))))
    for relative in files:
        dest = root / relative
        if not dest.resolve().is_relative_to(root):
            raise ValueError(f'Unsafe path {relative}')
        dest.parent.mkdir(parents=True, exist_ok=True)
        copyfile(stage / relative, dest)
    # A broken fixture or an unrelated setup error must fail before any negative test.
    check(root, reader)
    original = reader.read_text()
    reason = {BARRIER: 'thm:barrier missing proof', ACCESS: 'thm:access proof destinations',
              LOSS: 'thm:width proof parts'}[slug]
    accepted = []
    for name, altered in cases(original):
        reader.write_text(altered)
        try:
            with redirect_stdout(StringIO()):
                check(root, reader)
        except ValueError as exc:
            if reason not in str(exc):
                raise AssertionError(f'{name} rejected for the wrong reason') from exc
            print(f'Rejected {name} ({reason})')
        else:
            accepted.append(name)
    return accepted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site', type=Path)
    stage = parser.parse_args().site.resolve(strict=True)
    accepted = []
    with TemporaryDirectory() as tmp:
        for slug, cases in ((BARRIER, ordinary_cases), (ACCESS, section_cases), (LOSS, width_cases)):
            accepted.extend(run(stage, Path(tmp).resolve(), slug, cases))
    if accepted:
        raise AssertionError(f'Invalid Readers passed the gate: {accepted}')


if __name__ == '__main__':
    main()
