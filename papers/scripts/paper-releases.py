"""Preview stable paper releases. --apply publishes the highest existing vX.Y.Z tag.
Uses a fine-grained token from PAPER_RELEASES_TOKEN, then GH_TOKEN, then a
hidden prompt when authentication is required.
"""
import argparse, collections, json, re, time
from urllib.error import HTTPError, URLError
from urllib.request import Request
from paper_repos import api_open, auth, git, guard, owner, select

def versions(tags):
    return {tuple(map(int,t[1:].split("."))): t for t in tags
            if re.fullmatch(r"v(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)",t)}

def api(path, body=None):
    req = Request("https://api.github.com/repos/"+owner+"/"+path,headers=headers)
    if body is not None:
        req.add_header("Content-Type","application/json")
        req.data=json.dumps(body).encode()
    try:
        with api_open(req,timeout=30) as r:
            return json.load(r)
    except HTTPError as e:
        raise SystemExit(f"{path}: {e} {e.read(350).decode(errors='replace')}") from None
    except (TimeoutError,URLError) as e:
        raise SystemExit(f"{path}: {e}. Preview again before retrying.") from None

def pages(path):
    page = 1
    while True:
        rows = api(f"{path}?per_page=100&page={page}")
        yield from rows
        if len(rows)<100:
            return
        page += 1

def plan(name):
    repo = api(name)
    if (repo["full_name"] != f"{owner}/{name}" or repo["visibility"] != "public"
            or repo["archived"] or repo["disabled"] or repo["fork"]):
        return "skip", "ineligible repository"
    local = versions(git(name,"tag","--list").splitlines())
    tags = {r["name"]:r["commit"]["sha"] for r in pages(name+"/tags")}
    remote = versions(tags)
    if not local or not remote:
        return "skip", "no stable tag locally or on GitHub"
    tag = remote[max(remote)]
    here = local[max(local)]
    if tag != here:
        return "skip", f"local {here}, GitHub {tag}"
    sha = git(name,"rev-parse","--verify",f"refs/tags/{tag}^{{commit}}")
    if sha != tags[tag]:
        return "skip", f"{tag} commit differs"
    releases = list(pages(name+"/releases"))
    published = [r for r in releases if not r["draft"] and not r["prerelease"]]
    if published:
        last = api(name+"/releases/latest")["tag_name"]
        if last == tag:
            return "current",tag
        if not versions([last]) or max(versions([last])) >= max(remote):
            return "skip",f"review latest release {last} vs tag {tag}"
        if any(v > max(remote) for v in versions(r["tag_name"] for r in published)):
            return "skip","newer release already exists"
    else:
        last = "(none)"
    if any(r["tag_name"]==tag for r in releases):
        return "skip",f"release, draft or prerelease already exists for {tag}"
    return "ready",(last,tag,sha,repo["id"])

def run():
    global headers
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply",action="store_true",help="publish matching releases on GitHub")
    parser.add_argument("repos",nargs="*",help="active local paper repos (default: all)")
    args=parser.parse_args()
    names=select(args.repos)
    headers={"Accept":"application/vnd.github+json","User-Agent":"paper-releases"}
    headers.update(auth("releases",required=args.apply or len(names)>5))
    counts=collections.Counter()
    pending={}
    for name in names:
        status,detail=plan(name)
        counts[status]+=1
        if status=="ready":
            pending[name]=detail
            detail=f"{detail[0]} -> {detail[1]} ({detail[2][:10]})"
        print(status,name,detail,flush=True)
    print(dict(counts),flush=True)
    if args.apply:
        for name,expected in pending.items():
            guard(name)
            if plan(name)!=("ready",expected):
                raise SystemExit(f"{name}: changed during preview. Rerun.")
            _,tag,sha,_=expected
            result=api(name+"/releases",{"tag_name":tag,"name":tag,"body":tag,
                       "target_commitish":sha,"draft":False,"prerelease":False,
                       "generate_release_notes":False,"make_latest":"true"})
            print("published",result["html_url"],flush=True)
            if result["tag_name"]!=tag or result["body"]!=tag:
                raise SystemExit(f"{name}: check published content")
            time.sleep(2)
    if counts["skip"]:
        raise SystemExit(1)

if __name__=="__main__":
    run()
