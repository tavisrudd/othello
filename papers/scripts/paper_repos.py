"""Shared scope for the Pages and release commands. Python 3.11+."""
import getpass, os, re, subprocess, sys, tomllib
from pathlib import Path
from urllib.request import HTTPRedirectHandler, build_opener

papers = Path(__file__).resolve().parents[1]
root = Path.home() / "src/math-papers"
owner = "tavisrudd"
registry = tomllib.loads((papers/"repositories.toml").read_text())
if registry["destinations"]["github_owner"] != owner or root.is_symlink():
    raise SystemExit("Unexpected registry owner or checkout root")
active = {r["name"] for r in registry["repository"] if r["disposition"] == "active"}

def git(name, *args):
    env = {k:v for k,v in os.environ.items() if k != "GH_TOKEN" and not k.startswith(("GIT_", "PAPER_"))}
    return subprocess.check_output(["git","-C",root/name,*args],env=env,text=True).strip()

def guard(name):
    p = root/name
    if (name not in active or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", name)
            or p.is_symlink() or not (p/".git").is_dir() or (p/".git").is_symlink()
            or Path(git(name,"rev-parse","--show-toplevel")).resolve() != p.resolve()
            or git(name,"remote","get-url","--all","origin") != f"git@github.com:{owner}/{name}.git"):
        raise SystemExit(f"Refusing non-paper, missing checkout or wrong origin: {name}")

def warn(message):
    color = sys.stderr.isatty() and not os.environ.get("NO_COLOR")
    print(f"\033[1;33m{message}\033[0m" if color else message, file=sys.stderr, flush=True)

def select(requested):
    names = sorted(set(requested) or active)
    if not names:
        raise SystemExit("No active papers")
    if requested:
        for name in names:
            guard(name)
        return names
    # A registered paper may not be exported yet. Leave it out and do the rest.
    usable = []
    for name in names:
        try:
            guard(name)
        except (SystemExit, subprocess.CalledProcessError) as error:
            if isinstance(error, SystemExit):
                reason = "no local checkout yet" if not (root/name).exists() else str(error)
            else:
                reason = "no usable Git origin"
            warn(f"WARNING: skipping {name}: {reason}")
        else:
            usable.append(name)
    if not usable:
        raise SystemExit("No usable paper checkouts")
    return usable

def auth(action, required=True):
    key = "PAPER_"+action.upper()+"_TOKEN"
    keys = [key, "GH_TOKEN"]
    source = next((k for k in keys if os.environ.get(k)), None)
    token = os.environ[source] if source else None
    if not token and required:
        if not sys.stdin.isatty():
            raise SystemExit("Set "+" or ".join(keys)+" or run interactively")
        token = getpass.getpass(f"Fine-grained GitHub token for {action} (hidden): ")
    if not token and not required:
        return {}
    if not token or not re.fullmatch(r"github_pat_[A-Za-z0-9_]+", token):
        raise SystemExit("Expected a fine-grained personal access token for "+(source or key))
    return {"Authorization":"Bearer "+token}

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None

api_open = build_opener(NoRedirect).open
