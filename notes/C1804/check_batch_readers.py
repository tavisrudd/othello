"""Exercise the batch Readers on a generated summary or private preview."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from check_readers import HERE, browser


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site', type=Path)
    parser.add_argument('--trial', action='store_true', help='include the two pending Readers')
    args = parser.parse_args()
    site = args.site.resolve(strict=True)
    fixture = HERE/'batch_one/browserQA.html'
    if args.trial:
        with TemporaryDirectory() as folder:
            trial = Path(folder)/'trialQA.html'
            trial.symlink_to(fixture)
            browser(site, [trial])
    else:
        browser(site, [fixture])


if __name__ == '__main__':
    main()
