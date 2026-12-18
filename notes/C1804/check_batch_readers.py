"""Exercise the batch Readers on a generated summary or private preview."""
import argparse
from pathlib import Path

from check_readers import HERE, browser


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site', type=Path)
    args = parser.parse_args()
    site = args.site.resolve(strict=True)
    fixture = HERE/'batch_one/browserQA.html'
    browser(site, [fixture])


if __name__ == '__main__':
    main()
