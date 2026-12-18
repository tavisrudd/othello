"""Run only the private eight-paper Chromium fixture on a generated summary."""
import argparse
from pathlib import Path

from check_readers import HERE, browser


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site', type=Path)
    args = parser.parse_args()
    browser(args.site.resolve(strict=True), [HERE/'batch_one/browserQA.html'])


if __name__ == '__main__':
    main()
