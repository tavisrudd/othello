"""Enable public paper sites from main / in the othello registry. Default: preview.
For --apply, supply a fine-grained token via PAPER_PAGES_TOKEN, GH_TOKEN or
the hidden prompt, in that order. Preview and --check need no token.
"""

import argparse
import collections
import json
import re
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from paper_repos import api_open, auth, guard, owner, papers, root, select

headers = {"Accept": "application/vnd.github+json", "User-Agent": "paper-pages"}


def api(path, body=None):
    req = Request("https://api.github.com/" + path, headers=headers)
    if body is not None:
        req.add_header("Content-Type", "application/json")
        req.data = json.dumps(body).encode()
    try:
        with api_open(req, timeout=30) as response:
            return json.load(response)
    except HTTPError as ex:
        if ex.code in (301, 302, 404) and body is None and path.startswith("repos/"):
            return None
        if ex.code == 409 and body is not None:
            return None
        raise SystemExit(
            f"{path}: {ex} {ex.read(400).decode(errors='replace')}"
        ) from None
    except (URLError, TimeoutError) as ex:
        raise SystemExit(f"{path}: {ex}. Rerun to resume.") from None


def eligible(r, name):
    return (
        r
        and r["full_name"] == owner + "/" + name
        and r["visibility"] == "public"
        and not r["archived"]
        and not r["disabled"]
        and not r["fork"]
        and r["default_branch"] == "main"
    )


def check_pdf(url):
    try:
        req = Request(url, headers={"Range": "bytes=0-4", "User-Agent": "paper-pages"})
        with urlopen(req, timeout=20) as resp:
            return (
                resp.headers.get_content_type() == "application/pdf"
                and resp.read(5) == b"%PDF-"
            )
    except (URLError, TimeoutError):
        return False


catalogue = "\n".join(
    (papers / "summary" / f).read_text() for f in ("ABSTRACTS.md", "GUIDES.md")
)
pdfs = collections.defaultdict(set)
for repo, path in re.findall(
    r"https://" + re.escape(owner) + r"\.github\.io/([^/]+)/([^) ]+\.pdf)\)", catalogue
):
    pdfs[repo].add(path)


def marker(name):
    return root / name / ".git" / "paper-pages-enabled"


def cached(name):
    try:
        return marker(name).read_text() == f"{owner}/{name}\n"
    except (OSError, UnicodeError):
        return False


def record(name, enabled):
    path = marker(name)
    if not enabled:
        path.unlink(missing_ok=True)
    elif not cached(name):
        # A partial entry is a cache miss. Never follow a link when writing.
        path.unlink(missing_ok=True)
        with path.open("x") as out:
            out.write(f"{owner}/{name}\n")


def discover(names):
    if len(names) <= 5:
        return {name: api(f"repos/{owner}/{name}") for name in names}
    public = {}
    page = 1
    while True:
        batch = api(f"users/{owner}/repos?type=owner&per_page=100&page={page}")
        public.update({r["name"]: r for r in batch})
        if len(batch) < 100:
            return public
        page += 1


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="create missing sites")
    mode.add_argument(
        "--check",
        action="store_true",
        help="test public PDF URLs live and refresh the cache",
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="reconcile selected sites with GitHub, ignoring cached entries",
    )
    parser.add_argument(
        "repos", nargs="*", help="active repository names (default: all)"
    )
    args = parser.parse_args()
    names = select(args.repos)
    counts = collections.Counter()
    pending = []
    for name in names:
        if not args.refresh and not args.check and pdfs[name] and cached(name):
            counts["cached"] += 1
        else:
            pending.append(name)

    public = discover(pending) if pending else {}
    for name in pending:
        r = public.get(name)
        enabled = bool(eligible(r, name) and r["has_pages"])
        record(name, enabled)
        if not eligible(r, name) or not pdfs[name]:
            status = "skip-unavailable-or-ineligible"
        elif args.check:
            status = "verified" if enabled else "not-verified"
            for path in sorted(pdfs[name]):
                url = f"https://{owner}.github.io/{name}/{path}"
                if not check_pdf(url):
                    print("Check deployment or custom domain:", url)
                    status = "not-verified"
        elif enabled:
            status = "existing"
        elif not args.apply:
            status = "would-enable"
        else:
            if "Authorization" not in headers:
                headers.update(auth("pages"))
            path = f"repos/{owner}/{name}"
            current = api(path)
            if not eligible(current, name):
                status = "skip-unavailable-or-ineligible"
            elif current["has_pages"]:
                status = "existing"
                record(name, True)
            else:
                guard(name)
                site = api(path + "/pages", {"source": {"branch": "main", "path": "/"}})
                status = "requested" if site else "conflict-review"
                if site:
                    record(name, True)
                time.sleep(2)
        print(status, name, flush=True)
        counts[status] += 1
    print(dict(counts), sum(len(pdfs[n]) for n in names), "catalogued PDFs")
    if any(
        counts[k]
        for k in ("not-verified", "conflict-review", "skip-unavailable-or-ineligible")
    ):
        raise SystemExit(1)


if __name__ == "__main__":
    run()
