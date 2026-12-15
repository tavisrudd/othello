#!/usr/bin/env python3
"""Plan, materialize, verify, and safely refresh standalone paper exports.

Every export is derived from an immutable Git tree.  New candidates are materialized only into
absent paths.  Existing clean mirrors may be refreshed with ``sync``; that operation refuses path
deletions and public README or Zenodo-metadata loss unless the caller explicitly acknowledges the
metadata removal.
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import tomllib
import unicodedata
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
PAPER_REGISTRY = "lean/trust/papers.toml"
REPOSITORY_MAP = "papers/repositories.toml"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TEXT_SUFFIXES = {
    ".bib",
    ".dot",
    ".json",
    ".lean",
    ".md",
    ".nix",
    ".py",
    ".sh",
    ".sing",
    ".tex",
    ".toml",
    ".txt",
    ".yaml",
    ".yml",
}
TEXT_NAMES = {"Makefile", "README"}
TASK_ID_RE = re.compile(
    r"(?<![A-Za-z0-9])(?:"
    r"C(?:[89]\d|[1-9]\d{2,})(?!\d)|"
    r"c(?:[89]\d|[1-9]\d{2,})(?![0-9a-fA-F])"
    r")"
)
TASK_PATH_RE = re.compile(r"\bC(?:[89]\d|[1-9]\d{2,})\b", re.IGNORECASE)
REFERENCE_PATTERNS = (
    (
        "private-notes",
        re.compile(r"(?:^|[(`/\"'])(?:\.\./)*notes/"),
    ),
    ("paper-index", re.compile(r"\.\./papers-(?:index|planning)\.md")),
    ("local-home", re.compile(r"/home/tavis(?:/|$)")),
    ("file-uri", re.compile(r"file://")),
    ("private-handoff", re.compile(r"notes/handoffs/")),
    ("paper-root", re.compile(r"(?<![A-Za-z0-9_./-])papers/[A-Za-z0-9_.-]+/")),
    # C01--C15 are public mathematical class labels in two Clebsch manuscripts.
    # Lane/task identifiers in this repository begin at C80 or have three or
    # more digits, and have no place in a standalone paper repository.
    ("task-lane-id", TASK_ID_RE),
    (
        "internal-process",
        re.compile(
            r"\b(?:build-sys lane|owning lane|lane owner|fresh PDF-only review|"
            r"review round|queued for work|closure status|pre-release)\b",
            re.IGNORECASE,
        ),
    ),
)
PROCESS_PATH_RE = re.compile(
    r"(?:^|/)(?:"
    r"adversarial[^/]*(?:audit|review)|"
    r"claim-proof-novelty-ledger|"
    r"formal-statement-adequacy|"
    r"formalization-ledger|"
    r"final-reader-signoff|"
    r"literature-audit|"
    r"proof[_-]ledger|"
    r"public-export|"
    r"release-checklist|"
    r"second-draft-fix-plan|"
    r"[^/]*submission-checklist|"
    r"[^/]*quantum-checklist|"
    r"[^/]*cover-letter"
    r")\.md$",
    re.IGNORECASE,
)
ADMIN_PATH_RE = re.compile(
    r"(?:^|/)(?:"
    r"(?:submission|submissions|referee|referees|correspondence)(?:/|$)|"
    r"(?:submission|submission-record|referee-dossier|rebuttal|"
    r"response[-_]to[-_](?:editor|referee)|"
    r"final-reader-signoff|release-checklist|"
    r"[^/]*submission-checklist|[^/]*quantum-checklist|"
    r"[^/]*cover-letter)\.md$"
    r")",
    re.IGNORECASE,
)
GENERATED_DIRECTORY_NAMES = ("__pycache__",)
GENERATED_FILENAME_GLOBS = (
    "*.py[cod]",
    "*.aux",
    "*.bbl",
    "*.bcf",
    "*.blg",
    "*.fdb_latexmk",
    "*.fls",
    "*.log",
    "*.out",
    "*.run.xml",
    "*.synctex.gz",
    "*.xdv",
)
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
BARE_URL_RE = re.compile(r"https?://[^\s<>]+")


class Refused(RuntimeError):
    """The declared export boundary is unsafe or inconsistent."""


@dataclass(frozen=True)
class TreeEntry:
    mode: str
    kind: str
    oid: str
    size: int | None
    path: str


def git(*args: str, input_bytes: bytes | None = None) -> bytes:
    proc = subprocess.run(
        ["git", *args],
        cwd=REPO_ROOT,
        input=input_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode:
        detail = proc.stderr.decode("utf-8", "replace").strip()
        raise Refused(f"git {' '.join(args)} failed: {detail}")
    return proc.stdout


def git_text(ref: str, path: str) -> str:
    return git("show", f"{ref}:{path}").decode("utf-8")


def git_blob(oid: str) -> bytes:
    return git("cat-file", "blob", oid)


def load_toml(ref: str, path: str) -> dict[str, Any]:
    try:
        return tomllib.loads(git_text(ref, path))
    except (UnicodeDecodeError, tomllib.TOMLDecodeError) as error:
        raise Refused(f"{path} at {ref} is not valid UTF-8 TOML: {error}") from error


def resolve_commit(ref: str) -> str:
    return git("rev-parse", "--verify", f"{ref}^{{commit}}").decode().strip()


def tree_entries(commit: str, source: str) -> list[TreeEntry]:
    raw = git("ls-tree", "-rz", "-l", "--full-tree", commit, "--", source)
    entries: list[TreeEntry] = []
    for record in raw.split(b"\0"):
        if not record:
            continue
        meta, raw_path = record.split(b"\t", 1)
        mode, kind, oid, raw_size = meta.decode("ascii").split()
        path = raw_path.decode("utf-8")
        size = None if raw_size == "-" else int(raw_size)
        entries.append(TreeEntry(mode, kind, oid, size, path))
    return entries


def normalized_identity(value: str) -> str:
    return unicodedata.normalize("NFC", value).casefold()


def safe_relative(value: str, where: str) -> PurePosixPath:
    if not isinstance(value, str):
        raise Refused(f"{where} must be a string, got {value!r}")
    path = PurePosixPath(value)
    if path.is_absolute() or not path.parts or any(part in ("", ".", "..") for part in path.parts):
        raise Refused(f"{where} must be a nonempty normalized relative path: {value!r}")
    return path


def relative_to_source(entry: TreeEntry, source: str) -> str:
    prefix = source.rstrip("/") + "/"
    if not entry.path.startswith(prefix):
        raise Refused(f"Git returned {entry.path!r} outside declared source {source!r}")
    return entry.path[len(prefix) :]


def registry_index(registry: dict[str, Any]) -> dict[str, dict[str, Any]]:
    if registry.get("schema_version") != 1:
        raise Refused(f"{PAPER_REGISTRY} has unsupported schema_version")
    result: dict[str, dict[str, Any]] = {}
    for row in registry.get("paper", []):
        paper_id = row.get("id")
        if not isinstance(paper_id, str) or paper_id in result:
            raise Refused(f"{PAPER_REGISTRY} has missing or duplicate paper id {paper_id!r}")
        result[paper_id] = row
    return result


def validate_map(mapping: dict[str, Any], papers: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    if mapping.get("schema_version") != 1:
        raise Refused(f"{REPOSITORY_MAP} has unsupported schema_version")
    destinations = mapping.get("destinations", {})
    if destinations.get("local_root") != "~/src/math-papers":
        raise Refused("destination local_root must be exactly '~/src/math-papers'")
    if destinations.get("github_owner") != "tavisrudd":
        raise Refused("destination github_owner must be exactly 'tavisrudd'")

    repositories = mapping.get("repository", [])
    names: dict[str, str] = {}
    sources: dict[str, str] = {}
    claimed_ids: dict[str, str] = {}
    for row in repositories:
        name = row.get("name")
        source = row.get("source")
        if not isinstance(name, str) or not NAME_RE.fullmatch(name):
            raise Refused(f"invalid repository name {name!r}")
        identity = normalized_identity(name)
        if identity in names:
            raise Refused(f"repository names collide: {names[identity]!r} and {name!r}")
        names[identity] = name
        safe_relative(source, f"repository {name} source")
        if not source.startswith("papers/") or source.count("/") != 1:
            raise Refused(f"repository {name} source must be one immediate papers/ child")
        if source in sources:
            raise Refused(f"source {source!r} is mapped by both {sources[source]!r} and {name!r}")
        sources[source] = name
        disposition = row.get("disposition")
        if disposition not in {"active", "archive", "gated"}:
            raise Refused(f"repository {name} has invalid disposition {disposition!r}")
        ids = row.get("paper_ids")
        if not isinstance(ids, list) or not ids:
            raise Refused(f"repository {name} must declare at least one paper_ids entry")
        for paper_id in ids:
            if paper_id not in papers:
                raise Refused(f"repository {name} names unknown paper id {paper_id!r}")
            if paper_id in claimed_ids:
                raise Refused(
                    f"paper id {paper_id!r} is claimed by {claimed_ids[paper_id]!r} and {name!r}"
                )
            if papers[paper_id]["dir"] != source:
                raise Refused(
                    f"repository {name} source {source!r} disagrees with {paper_id!r} registry dir "
                    f"{papers[paper_id]['dir']!r}"
                )
            claimed_ids[paper_id] = name

    missing = sorted(set(papers) - set(claimed_ids))
    if missing:
        raise Refused(f"registered paper ids have no repository mapping: {', '.join(missing)}")
    return repositories


def excluded_symlinks(row: dict[str, Any]) -> dict[str, str]:
    result: dict[str, str] = {}
    for rule in row.get("exclude_symlink", []):
        path = rule.get("path")
        reason = rule.get("reason")
        safe_relative(path, f"repository {row['name']} excluded symlink")
        if path in result:
            raise Refused(f"repository {row['name']} repeats symlink disposition for {path!r}")
        if not isinstance(reason, str) or not reason.strip():
            raise Refused(f"repository {row['name']} symlink {path!r} needs a reason")
        result[path] = reason
    return result


def excluded_paths(row: dict[str, Any]) -> dict[str, str]:
    result: dict[str, str] = {}
    for rule in row.get("exclude_path", []):
        path = rule.get("path")
        reason = rule.get("reason")
        safe_relative(path, f"repository {row['name']} excluded path")
        if path in result:
            raise Refused(f"repository {row['name']} repeats path exclusion for {path!r}")
        if not isinstance(reason, str) or not reason.strip():
            raise Refused(f"repository {row['name']} path {path!r} needs a reason")
        result[path] = reason
    return result


def excluded_globs(row: dict[str, Any]) -> dict[str, str]:
    result: dict[str, str] = {}
    for rule in row.get("exclude_glob", []):
        pattern = rule.get("pattern")
        reason = rule.get("reason")
        if (
            not isinstance(pattern, str)
            or not pattern
            or PurePosixPath(pattern).is_absolute()
            or ".." in PurePosixPath(pattern).parts
        ):
            raise Refused(
                f"repository {row['name']} excluded glob must be a safe relative pattern"
            )
        if pattern in result:
            raise Refused(
                f"repository {row['name']} repeats excluded glob {pattern!r}"
            )
        if not isinstance(reason, str) or not reason.strip():
            raise Refused(
                f"repository {row['name']} excluded glob {pattern!r} needs a reason"
            )
        result[pattern] = reason
    return result


def resolve_glob_exclusions(
    repository: str,
    patterns: dict[str, str],
    paths: set[str],
) -> set[str]:
    result: set[str] = set()
    for pattern in patterns:
        matches = {path for path in paths if fnmatch.fnmatchcase(path, pattern)}
        if not matches:
            raise Refused(
                f"repository {repository} excluded glob matches no paths: {pattern!r}"
            )
        overlap = result & matches
        if overlap:
            raise Refused(
                f"repository {repository} excluded globs overlap at: "
                f"{', '.join(sorted(overlap))}"
            )
        result.update(matches)
    return result


def excluded_release_outputs(
    row: dict[str, Any], papers: dict[str, dict[str, Any]]
) -> set[str]:
    include = row.get("include_release_pdfs", False)
    if not isinstance(include, bool):
        raise Refused(f"repository {row['name']} include_release_pdfs must be boolean")
    if include:
        return set()
    return {str(PurePosixPath(papers[paper_id]["main"]).with_suffix(".pdf")) for paper_id in row["paper_ids"]}


def release_output_policy(row: dict[str, Any]) -> str:
    """Return the disposition of tracked release PDFs in an export.

    ``immutable-source`` means that the exporter copies the content-addressed
    bytes from the selected source commit.  Disposable builds may overwrite
    their own copies, but those rebuilt bytes are never a forward-export
    input; forward deltas are computed from a fresh materialization.
    """
    include = row.get("include_release_pdfs", False)
    policy = row.get("release_output_policy")
    if not include:
        if policy is not None:
            raise Refused(
                f"repository {row['name']} declares release_output_policy but excludes release PDFs"
            )
        return "excluded"
    if policy is None:
        return "legacy-unspecified"
    if policy != "immutable-source":
        raise Refused(
            f"repository {row['name']} has unsupported release_output_policy {policy!r}"
        )
    return policy


def rewrite_rules(row: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    result: dict[str, list[dict[str, Any]]] = {}
    for rule in row.get("rewrite", []):
        path = rule.get("path")
        old = rule.get("old")
        new = rule.get("new")
        count = rule.get("expected_count")
        reason = rule.get("reason")
        safe_relative(path, f"repository {row['name']} rewrite path")
        if not isinstance(old, str) or not old or not isinstance(new, str):
            raise Refused(f"repository {row['name']} rewrite {path!r} needs nonempty old/string new")
        if not isinstance(count, int) or count < 1:
            raise Refused(f"repository {row['name']} rewrite {path!r} needs positive expected_count")
        if not isinstance(reason, str) or not reason.strip():
            raise Refused(f"repository {row['name']} rewrite {path!r} needs a reason")
        result.setdefault(path, []).append(rule)
    return result


def apply_rewrites(
    repository: str, path: str, data: bytes, rules: dict[str, list[dict[str, Any]]]
) -> tuple[bytes, list[dict[str, Any]]]:
    applied: list[dict[str, Any]] = []
    if path not in rules:
        return data, applied
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as error:
        raise Refused(f"repository {repository} cannot rewrite non-UTF-8 file {path!r}") from error
    for rule in rules[path]:
        observed = text.count(rule["old"])
        if observed != rule["expected_count"]:
            raise Refused(
                f"repository {repository} rewrite drift in {path!r}: expected "
                f"{rule['expected_count']} occurrence(s), observed {observed}"
            )
        text = text.replace(rule["old"], rule["new"])
        applied.append(
            {
                "expected_count": rule["expected_count"],
                "new": rule["new"],
                "old": rule["old"],
                "reason": rule["reason"],
            }
        )
    return text.encode(), applied


def is_scannable(path: str, size: int) -> bool:
    pure = PurePosixPath(path)
    return size <= 2_000_000 and (pure.suffix.lower() in TEXT_SUFFIXES or pure.name in TEXT_NAMES)


def scan_references(
    entries: list[TreeEntry],
    source: str,
    excluded: set[str],
    repository: str,
    rewrites: dict[str, list[dict[str, Any]]],
) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    for entry in entries:
        rel = relative_to_source(entry, source)
        # Publication administration never belongs in a paper tree.  Check it
        # before exclusions so registry configuration cannot mask a leak.
        is_administration = bool(ADMIN_PATH_RE.search(rel))
        if is_administration:
            findings.append(
                {"code": "publication-administration-file", "path": rel, "line": 0}
            )
        if rel in excluded or entry.mode == "120000" or entry.kind != "blob":
            continue
        if TASK_PATH_RE.search(rel):
            findings.append({"code": "task-lane-path", "path": rel, "line": 0})
        if not is_administration and PROCESS_PATH_RE.search(rel):
            findings.append({"code": "internal-process-file", "path": rel, "line": 0})
        size = entry.size or 0
        if not is_scannable(rel, size):
            continue
        try:
            data, _ = apply_rewrites(repository, rel, git_blob(entry.oid), rewrites)
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            continue
        for line_number, line in enumerate(text.splitlines(), 1):
            for code, pattern in REFERENCE_PATTERNS:
                if pattern.search(line):
                    findings.append({"code": code, "path": rel, "line": line_number})
    return findings


def content_role(path: str) -> str:
    pure = PurePosixPath(path)
    if pure.suffix.lower() == ".pdf":
        return "release-output"
    if pure.suffix.lower() in {".tex", ".bib", ".sty", ".cls"}:
        return "manuscript-source"
    if pure.suffix.lower() in {".png", ".jpg", ".jpeg", ".pdf", ".svg", ".eps"}:
        return "figure"
    if "verification" in pure.parts or pure.suffix.lower() in {".py", ".sh", ".json", ".sha256"}:
        return "verification"
    return "support"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def repository_git(root: Path, *args: str) -> bytes:
    proc = subprocess.run(
        ["git", *args],
        cwd=root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode:
        raise Refused(
            f"git {' '.join(args)} failed in {root}: {proc.stderr.decode().strip()}"
        )
    return proc.stdout


def protected_readme_targets(data: bytes) -> set[str]:
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as error:
        raise Refused(f"README.md is not UTF-8: {error}") from error
    targets = set(MARKDOWN_LINK_RE.findall(text))
    targets.update(match.rstrip(".,;:") for match in BARE_URL_RE.findall(text))
    return {
        target
        for target in targets
        if target.startswith(("http://", "https://"))
        or target.partition("?")[0].lower().endswith(".pdf")
    }


def metadata_regressions(current: Path, candidate: Path) -> list[str]:
    regressions: list[str] = []
    current_readme = current / "README.md"
    candidate_readme = candidate / "README.md"
    if current_readme.is_file() and candidate_readme.is_file():
        removed = sorted(
            protected_readme_targets(current_readme.read_bytes())
            - protected_readme_targets(candidate_readme.read_bytes())
        )
        regressions.extend(f"README.md removes link {target!r}" for target in removed)

    current_zenodo = current / ".zenodo.json"
    candidate_zenodo = candidate / ".zenodo.json"
    if current_zenodo.is_file() and candidate_zenodo.is_file():
        try:
            old = json.loads(current_zenodo.read_text(encoding="utf-8"))
            new = json.loads(candidate_zenodo.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            raise Refused(f"cannot compare .zenodo.json metadata: {error}") from error
        for key in ("title", "creators", "license", "upload_type", "publication_type"):
            if old.get(key) and not new.get(key):
                regressions.append(f".zenodo.json removes nonempty field {key!r}")
        old_related = {
            (item.get("identifier"), item.get("relation"))
            for item in old.get("related_identifiers", [])
            if isinstance(item, dict)
        }
        new_related = {
            (item.get("identifier"), item.get("relation"))
            for item in new.get("related_identifiers", [])
            if isinstance(item, dict)
        }
        regressions.extend(
            f".zenodo.json removes related identifier {identifier!r} ({relation!r})"
            for identifier, relation in sorted(old_related - new_related)
        )
    return regressions


def plan_repository(
    commit: str, row: dict[str, Any], papers: dict[str, dict[str, Any]]
) -> dict[str, Any]:
    source = row["source"]
    entries = tree_entries(commit, source)
    if not entries:
        raise Refused(f"repository {row['name']} source tree is empty at {commit}")
    by_relative = {relative_to_source(entry, source): entry for entry in entries}
    main_sources = [papers[paper_id]["main"] for paper_id in row["paper_ids"]]
    for main in main_sources:
        entry = by_relative.get(main)
        if entry is None or entry.kind != "blob" or entry.mode == "120000":
            raise Refused(f"repository {row['name']} main source {main!r} is absent or not regular")

    exclusions = excluded_symlinks(row)
    path_exclusions = excluded_paths(row)
    glob_rules = excluded_globs(row)
    glob_exclusions = resolve_glob_exclusions(
        row["name"], glob_rules, set(by_relative)
    )
    release_outputs = excluded_release_outputs(row, papers)
    rewrites = rewrite_rules(row)
    symlinks = {path: entry for path, entry in by_relative.items() if entry.mode == "120000"}
    undeclared = sorted(set(symlinks) - set(exclusions))
    stale = sorted(set(exclusions) - set(symlinks))
    if undeclared:
        raise Refused(
            f"repository {row['name']} has symlinks with no disposition: {', '.join(undeclared)}"
        )
    if stale:
        raise Refused(
            f"repository {row['name']} declares exclusions that are not symlinks: {', '.join(stale)}"
        )
    overlap = sorted(set(exclusions) & (set(path_exclusions) | glob_exclusions))
    if overlap:
        raise Refused(
            f"repository {row['name']} excludes paths as both symlinks and regular files: "
            f"{', '.join(overlap)}"
        )
    invalid_path_exclusions = sorted(
        path
        for path in path_exclusions
        if path not in by_relative
        or by_relative[path].kind != "blob"
        or by_relative[path].mode == "120000"
    )
    if invalid_path_exclusions:
        raise Refused(
            f"repository {row['name']} path exclusions are absent or not regular files: "
            f"{', '.join(invalid_path_exclusions)}"
        )
    excluded_mains = sorted(
        set(main_sources) & (set(path_exclusions) | glob_exclusions)
    )
    if excluded_mains:
        raise Refused(
            f"repository {row['name']} cannot exclude main source(s): {', '.join(excluded_mains)}"
        )

    regular = [
        entry
        for path, entry in by_relative.items()
        if entry.kind == "blob"
        and entry.mode != "120000"
        and path not in exclusions
        and path not in path_exclusions
        and path not in glob_exclusions
        and path not in release_outputs
    ]
    stale_rewrites = sorted(set(rewrites) - set(by_relative))
    if stale_rewrites:
        raise Refused(f"repository {row['name']} rewrites absent paths: {', '.join(stale_rewrites)}")
    references = scan_references(
        entries,
        source,
        set(exclusions) | set(path_exclusions) | glob_exclusions,
        row["name"],
        rewrites,
    )
    return {
        "name": row["name"],
        "source": source,
        "disposition": row["disposition"],
        "paper_ids": row["paper_ids"],
        "main_sources": main_sources,
        "files": len(regular),
        "bytes": sum(entry.size or 0 for entry in regular),
        "excluded_symlinks": len(exclusions),
        "excluded_paths": len(path_exclusions) + len(glob_exclusions),
        "excluded_globs": len(glob_rules),
        "excluded_release_outputs": sorted(release_outputs & set(by_relative)),
        "release_output_policy": release_output_policy(row),
        "reference_findings": references,
        "local_path": f"~/src/math-papers/{row['name']}",
        "github": f"tavisrudd/{row['name']}",
    }


def selected_repository(
    commit: str, repository: str
) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    papers = registry_index(load_toml(commit, PAPER_REGISTRY))
    repositories = validate_map(load_toml(commit, REPOSITORY_MAP), papers)
    matches = [row for row in repositories if row["name"] == repository]
    if not matches:
        raise Refused(f"no mapped repository named {repository!r}")
    return matches[0], papers


def build_plan(source_ref: str, repository: str | None = None) -> dict[str, Any]:
    commit = resolve_commit(source_ref)
    papers = registry_index(load_toml(commit, PAPER_REGISTRY))
    repositories = validate_map(load_toml(commit, REPOSITORY_MAP), papers)
    if repository is not None:
        repositories = [row for row in repositories if row["name"] == repository]
        if not repositories:
            raise Refused(f"no mapped repository named {repository!r}")
    plans = [plan_repository(commit, row, papers) for row in repositories]
    return {"schema_version": 1, "source_commit": commit, "repositories": plans}


def materialize_repository(source_ref: str, repository: str, out: Path) -> dict[str, Any]:
    commit = resolve_commit(source_ref)
    row, papers = selected_repository(commit, repository)
    if row["disposition"] != "active":
        raise Refused(
            f"repository {repository!r} is {row['disposition']!r}, not active; materialization refused"
        )
    plan = plan_repository(commit, row, papers)
    if plan["reference_findings"]:
        raise Refused(
            f"repository {repository!r} has {len(plan['reference_findings'])} unresolved "
            "private-reference finding(s)"
        )
    out = out.expanduser()
    if out.exists():
        raise Refused(f"destination already exists: {out}")
    if not out.parent.is_dir():
        raise Refused(f"destination parent does not exist: {out.parent}")

    source = row["source"]
    exclusions = excluded_symlinks(row)
    path_exclusions = excluded_paths(row)
    glob_exclusions = resolve_glob_exclusions(
        row["name"],
        excluded_globs(row),
        {relative_to_source(entry, source) for entry in tree_entries(commit, source)},
    )
    release_outputs = excluded_release_outputs(row, papers)
    rewrites = rewrite_rules(row)
    entries = tree_entries(commit, source)
    payloads: list[tuple[str, bytes, str, str]] = []
    manifest_files: list[dict[str, Any]] = []
    for entry in entries:
        rel = relative_to_source(entry, source)
        if (
            rel in exclusions
            or rel in path_exclusions
            or rel in glob_exclusions
            or rel in release_outputs
        ):
            continue
        if entry.kind != "blob" or entry.mode == "120000":
            raise Refused(f"repository {repository!r} contains unsupported tree entry {rel!r}")
        data, applied_rewrites = apply_rewrites(repository, rel, git_blob(entry.oid), rewrites)
        payloads.append((rel, data, entry.mode, entry.oid))
        manifest_files.append(
            {
                "bytes": len(data),
                "mode": entry.mode,
                "path": rel,
                "role": content_role(rel),
                "sha256": sha256(data),
                "source_blob": entry.oid,
                "rewrites": applied_rewrites,
            }
        )

    reserved = {"PROVENANCE.md", "export-manifest.json", ".nojekyll"}
    collisions = sorted(reserved & {path for path, _, _, _ in payloads})
    if collisions:
        raise Refused(f"repository {repository!r} source collides with generated files: {collisions}")
    content_sha256 = sha256(
        "".join(
            f"{item['path']}\0{item['sha256']}\n"
            for item in sorted(manifest_files, key=lambda item: item["path"])
        ).encode()
    )
    provenance = (
        "# Export provenance\n\n"
        f"- Public repository: `https://github.com/tavisrudd/{repository}`\n"
        f"- Exported-content SHA-256: `{content_sha256}`\n"
        "- Export method: deterministic, content-addressed source materialization.\n"
        "- File hashes are recorded in `export-manifest.json`; the public Git commit "
        "is the repository's own `git rev-parse HEAD`.\n"
        "- Private source-authority and exporter-registry identifiers are deliberately "
        "not part of this public provenance record.\n"
    ).encode()
    payloads.append(("PROVENANCE.md", provenance, "100644", "generated"))
    manifest_files.append(
        {
            "bytes": len(provenance),
            "mode": "100644",
            "path": "PROVENANCE.md",
                "role": "provenance",
                "sha256": sha256(provenance),
                "source_blob": None,
            }
        )
    # Serve PDFs and other static files directly on branch-based GitHub Pages.
    # Like .gitignore, this is export support outside the scholarly content hash.
    payloads.append((".nojekyll", b"", "100644", "generated"))
    manifest_files.append(
        {
            "bytes": 0,
            "mode": "100644",
            "path": ".nojekyll",
            "role": "export-support",
            "sha256": sha256(b""),
            "source_blob": None,
        }
    )
    if ".gitignore" not in {path for path, _, _, _ in payloads}:
        ignore = (
            "".join(f"{name}/\n" for name in GENERATED_DIRECTORY_NAMES)
            + "".join(f"{pattern}\n" for pattern in GENERATED_FILENAME_GLOBS)
            + "".join(f"/{path}\n" for path in sorted(release_outputs))
        ).encode()
        payloads.append((".gitignore", ignore, "100644", "generated"))
        manifest_files.append(
            {
                "bytes": len(ignore),
                "mode": "100644",
                "path": ".gitignore",
                "role": "export-support",
                "sha256": sha256(ignore),
                "source_blob": None,
            }
        )

    manifest = {
        "schema_version": 1,
        "content_sha256": content_sha256,
        "github": f"tavisrudd/{repository}",
        "main_sources": plan["main_sources"],
        "manifest_self_excluded": True,
        "repository": repository,
        "excluded_symlinks": [
            {"path": path, "reason": reason} for path, reason in sorted(exclusions.items())
        ],
        "excluded_path_count": len(path_exclusions) + len(glob_exclusions),
        "excluded_release_outputs": sorted(release_outputs),
        "files": sorted(manifest_files, key=lambda item: item["path"]),
    }
    manifest_bytes = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    payloads.append(("export-manifest.json", manifest_bytes, "100644", "generated"))

    out.mkdir()
    for rel, data, mode, _ in sorted(payloads):
        destination = out / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        destination.chmod(0o755 if mode == "100755" else 0o644)
    return manifest


def sync_repository(
    source_ref: str,
    repository: str,
    root: Path,
    *,
    allow_metadata_removal: bool = False,
) -> dict[str, Any]:
    root = root.expanduser().resolve()
    if root.name != repository:
        raise Refused(
            f"destination basename {root.name!r} does not match repository {repository!r}"
        )
    if not (root / ".git").exists():
        raise Refused(f"destination is not a Git worktree: {root}")
    if repository_git(root, "status", "--porcelain", "--untracked-files=normal"):
        raise Refused(f"destination worktree is dirty: {root}")
    remote = repository_git(root, "remote", "get-url", "--push", "origin").decode().strip()
    expected_remote = re.compile(
        rf"(?:github\.com[:/])tavisrudd/{re.escape(repository)}(?:\.git)?$"
    )
    if not expected_remote.search(remote):
        raise Refused(
            f"destination origin {remote!r} is not tavisrudd/{repository} on GitHub"
        )

    with tempfile.TemporaryDirectory(prefix=f".{repository}-export-", dir=root.parent) as tmp:
        candidate = Path(tmp) / repository
        manifest = materialize_repository(source_ref, repository, candidate)
        candidate_paths = {
            item["path"] for item in manifest["files"]
        } | {"export-manifest.json"}
        tracked = {
            path.decode("utf-8")
            for path in repository_git(root, "ls-files", "-z").split(b"\0")
            if path
        }
        removed_paths = sorted(tracked - candidate_paths)
        if removed_paths:
            raise Refused(
                "sync would remove tracked destination paths; reconcile them explicitly first: "
                f"{removed_paths}"
            )
        regressions = metadata_regressions(root, candidate)
        if regressions and not allow_metadata_removal:
            raise Refused(
                "sync would remove public metadata; move it to the authoritative source or pass "
                f"--allow-metadata-removal: {regressions}"
            )

        changed = 0
        for rel in sorted(candidate_paths):
            source = candidate / rel
            destination = root / rel
            data = source.read_bytes()
            if not destination.is_file() or destination.read_bytes() != data:
                changed += 1
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(data)
            destination.chmod(source.stat().st_mode & 0o777)

    manifest["synced_files_changed"] = changed
    return manifest


def command_plan(args: argparse.Namespace) -> int:
    document = build_plan(args.source_ref, args.repository)
    if args.json:
        print(json.dumps(document, indent=2, sort_keys=True))
    else:
        print(f"source_commit={document['source_commit']}")
        for item in document["repositories"]:
            print(
                f"{item['name']}: {item['disposition']} mains={len(item['main_sources'])} "
                f"files={item['files']} bytes={item['bytes']} "
                f"excluded_symlinks={item['excluded_symlinks']} "
                f"reference_findings={len(item['reference_findings'])}"
            )
    return 0


def command_audit(args: argparse.Namespace) -> int:
    document = build_plan(args.source_ref, args.repository)
    findings = [
        {"repository": item["name"], **finding}
        for item in document["repositories"]
        for finding in item["reference_findings"]
    ]
    if args.json:
        print(
            json.dumps(
                {
                    "schema_version": 1,
                    "source_commit": document["source_commit"],
                    "findings": findings,
                },
                indent=2,
                sort_keys=True,
            )
        )
    else:
        for finding in findings:
            print(
                f"{finding['repository']}: {finding['code']} "
                f"{finding['path']}:{finding['line']}"
            )
        print(f"findings={len(findings)}")
    return 1 if findings else 0


def command_materialize(args: argparse.Namespace) -> int:
    manifest = materialize_repository(args.source_ref, args.repository, args.out)
    print(
        f"materialized={args.out.expanduser()} repository={manifest['repository']} "
        f"content_sha256={manifest['content_sha256']} files={len(manifest['files']) + 1}"
    )
    return 0


def command_sync(args: argparse.Namespace) -> int:
    manifest = sync_repository(
        args.source_ref,
        args.repository,
        args.root,
        allow_metadata_removal=args.allow_metadata_removal,
    )
    print(
        f"synced={args.root.expanduser()} repository={manifest['repository']} "
        f"content_sha256={manifest['content_sha256']} "
        f"changed={manifest['synced_files_changed']}"
    )
    return 0


def verify_materialized_tree(root: Path) -> dict[str, Any]:
    root = root.expanduser().resolve()
    manifest_path = root / "export-manifest.json"
    if not manifest_path.is_file():
        raise Refused(f"missing export manifest: {manifest_path}")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise Refused(f"invalid export manifest {manifest_path}: {error}") from error
    if manifest.get("schema_version") != 1 or manifest.get("manifest_self_excluded") is not True:
        raise Refused("unsupported or malformed export manifest")

    expected = {"export-manifest.json"}
    for item in manifest.get("files", []):
        rel = item.get("path")
        safe_relative(rel, "manifest file path")
        if rel in expected:
            raise Refused(f"duplicate manifest path {rel!r}")
        expected.add(rel)
        path = root / rel
        if not path.is_file() or path.is_symlink():
            raise Refused(f"manifest file is missing, non-regular, or a symlink: {rel}")
        data = path.read_bytes()
        if len(data) != item.get("bytes") or sha256(data) != item.get("sha256"):
            raise Refused(f"manifest hash/size mismatch: {rel}")
        expected_mode = 0o755 if item.get("mode") == "100755" else 0o644
        if path.stat().st_mode & 0o777 != expected_mode:
            raise Refused(f"manifest mode mismatch: {rel}")

    if (root / ".git").exists():
        proc = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=root,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        if proc.returncode:
            raise Refused(f"cannot list tracked candidate files: {proc.stderr.decode().strip()}")
        observed = {path.decode("utf-8") for path in proc.stdout.split(b"\0") if path}
    else:
        ignored_paths = set(manifest.get("excluded_release_outputs", []))

        def ignored_generated(rel: str) -> bool:
            pure = PurePosixPath(rel)
            return (
                rel in ignored_paths
                or any(part in GENERATED_DIRECTORY_NAMES for part in pure.parts[:-1])
                or any(
                    fnmatch.fnmatchcase(pure.name, pattern)
                    for pattern in GENERATED_FILENAME_GLOBS
                )
            )

        observed = {
            str(path.relative_to(root))
            for path in root.rglob("*")
            if path.is_file()
            and ".git" not in path.relative_to(root).parts
            and not ignored_generated(str(path.relative_to(root)))
        }
    missing = sorted(expected - observed)
    extra = sorted(observed - expected)
    if missing or extra:
        raise Refused(f"candidate tree mismatch: missing={missing}, extra={extra}")
    return manifest


def command_verify(args: argparse.Namespace) -> int:
    manifest = verify_materialized_tree(args.root)
    print(
        f"verified={args.root.expanduser()} repository={manifest['repository']} "
        f"content_sha256={manifest['content_sha256']} tracked_files={len(manifest['files']) + 1}"
    )
    return 0


def add_common_arguments(command: argparse.ArgumentParser) -> None:
    command.add_argument("--source-ref", default="HEAD")
    command.add_argument("--repository")
    command.add_argument("--json", action="store_true")


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    subparsers = result.add_subparsers(dest="command", required=True)
    plan = subparsers.add_parser("plan", help="read-only inventory from an immutable Git tree")
    add_common_arguments(plan)
    plan.set_defaults(function=command_plan)
    audit = subparsers.add_parser(
        "audit", help="fail when selected immutable source blobs contain private-repository coupling"
    )
    add_common_arguments(audit)
    audit.set_defaults(function=command_audit)
    materialize = subparsers.add_parser(
        "materialize", help="write one clean active candidate to a new empty path"
    )
    materialize.add_argument("--source-ref", default="HEAD")
    materialize.add_argument("--repository", required=True)
    materialize.add_argument("--out", required=True, type=Path)
    materialize.set_defaults(function=command_materialize)
    sync = subparsers.add_parser(
        "sync",
        help="safely refresh one clean Git mirror without deleting paths or public metadata",
    )
    sync.add_argument("--source-ref", default="HEAD")
    sync.add_argument("--repository", required=True)
    sync.add_argument("--root", required=True, type=Path)
    sync.add_argument("--allow-metadata-removal", action="store_true")
    sync.set_defaults(function=command_sync)
    verify = subparsers.add_parser(
        "verify", help="verify one candidate's tracked tree against its canonical export manifest"
    )
    verify.add_argument("--root", required=True, type=Path)
    verify.set_defaults(function=command_verify)
    return result


def main() -> int:
    args = parser().parse_args()
    try:
        return args.function(args)
    except Refused as error:
        print(f"REFUSED: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
