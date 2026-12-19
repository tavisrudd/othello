# Export and mirror conventions: papers and Lean

This guide is the routed reference for moving validated work out of the
monorepo into its public downstream trees. Read it completely before touching
any repository under `~/src/lean/` or `~/src/math-papers/`, before any
area export, certificate-package migration, paper-bridge re-pin, or standalone paper
synchronization.

## Edit authorities and tree roles

Shared-library and paper editing happens in the monorepo:

- **Shared Lean sources:** `~/src/othello/lean/` is the authority for the
  human-scale library and semantic APIs consumed by certificate packages.
  Follow `lean/AGENTS.md` for every edit, build, or generator run.
- **Paper sources:** `~/src/othello/papers/<paper>/` is the only tree where
  manuscript, verification-script, and manifest edits happen.

Certificate-only source is the narrow exception.  Once a certificate package
has passed a byte-for-byte provenance migration, its repository under
`~/src/lean/finitegeom-*` is the authority for its generated leaves,
package-private checker composition, aggregate certificate gate, and generator.
Those files must not also exist in the monorepo or `finitegeom`. Every heavyweight
certificate package imports Mathlib only, owns the frozen local model needed to state
its terminal, and exposes an audited mathematical certificate aggregate. A cheap
paper bridge imports both the certificate and the human finitegeom API, proves their
compatibility, and transports the terminal. Neither finitegeom nor a certificate
package imports the other. Shared definitions and reusable reductions remain
monorepo-owned.

Everything else downstream is a tooled export target, written only by the guarded
tools named below and only as ordinary forward commits:

- `~/src/lean/finitegeom` — the finitegeom repository, holding the exported
  shared Lean library. Its content changes only by adopting an area-export delta.
- `~/src/lean/finitegeom-*` — Mathlib-only certificate packages and cheap paper
  bridges. Package-private certificate sources change in their owning repository;
  paper bridges pin the certificate and finitegeom revisions they compare.
- `~/src/math-papers/<paper-repo>` — standalone paper mirrors with
  independent histories. Their content changes only by
  `papers/scripts/export-paper-repos.py sync`.

Before the first export of a new paper, add its `.zenodo.json` to the
authoritative paper root and include it in the committed source tree used by
the exporter.  This is a mandatory part of first-export preparation, even when
no Zenodo deposit has yet been created.

Every new paper repository also needs GitHub Pages. Include the
[Pages checklist](#github-pages-and-pdf-links) in the first-push handoff.

A public Lean repository README is solely for external reviewers: mathematical
scope, trust boundary, verification command, citation, and license. It does not
describe synchronization, internal repository roles, publication gates, or DOI
version workflow, and it does not call a repository a “mirror” or an “authority.”

Do not create ad hoc clones, worktrees, scratch checkouts, or candidate trees
inside `~/src/lean/` or `~/src/math-papers/`. Exporter candidate trees belong
in disk-backed cache directories (for example
`~/.cache/othello-lean-build/area-export/`), and stray copies of these
repositories anywhere else are not authorities for anything. Never push any of
these repositories; publishing is the author's decision. Synchronization of
shared sources and papers is one-way, monorepo to downstream: edit and validate
here first, then export. Certificate-package authority is also one-way:
package-private sources never flow back into the monorepo or finitegeom. A mirror is
never merged back.

## Paper export to `~/src/math-papers/`

Before export, check the private record required by `notes/editorial/checklist.md`
for this alias and revision. Verify the approved scope, review disposition and
applicable validation results. Keep that record outside the export allowlist.
For a presentation or metadata correction, carry forward the approved scope
and record the affected checks. Confirm the local version tag points at the
verified mirror commit and include it in the handoff.

### Commit messages in a published repository are published prose

Every commit message in a repository that will be public — the paper
repositories under `~/src/math-papers/`, exported Lean packages, and the
snapshot branch of any exported software repository — is read by strangers and
is part of what is published. Write those messages for that audience: what the
revision contains and what changed for a reader, in the register of release
notes or a revision summary.

Nothing internal belongs in them: no task identifier, no monorepo path or
private revision hash, no handoff, lane, report title or session vocabulary, no
"as requested", "per the review", "phase 2", or account of who asked for what.
Private repositories keep their ordinary commit messages, task identifiers
included; the rule binds only messages that ship.

A stripped message must stay accurate. Remove the internal provenance, keep the
substance and any limit a reader needs.

### Keep publication administration out of paper trees

The authoritative paper root and every public paper export contain only the
scholarly artifact and the public material needed to understand, verify,
build, cite, or license it.  They must not contain publication-administration
material, including cover letters, submission checklists, editor or referee
correspondence, response letters, author-signoff worksheets, venue forms, or
private packaging notes.  A directory named `submission/`, `referee/`,
`correspondence/`, or an equivalent is therefore forbidden under a paper root
and must never be added to a paper export allowlist.

Keep such material under the appropriate private `notes/` subtree, outside
the paper root and outside every exporter-owned path.  Moving it there is not
mere filename hygiene: publication correspondence can reveal identities,
workflow state, private comments, or claims that are not part of the reviewed
scholarly record.

Before the first export and before every refresh, inspect the proposed path
set as an allowlist.  Do not export an entire paper directory merely because
it is convenient.  The allowlist may include manuscript sources and PDFs,
public appendices, reproducibility and verification material, software meant
for release, and public citation/license/release metadata.  If a new path does
not clearly serve one of those public functions, leave it out and relocate it
before synchronization.  An explicit author decision to publish a piece of
correspondence is a separate publication action; it does not make
administrative material part of the default paper export.

Tool: `papers/scripts/export-paper-repos.py` (plan / audit / materialize /
sync / verify). Registry: `papers/repositories.toml` maps each paper root to
its repository name, exclusions, rewrites, and disposition;
`lean/trust/papers.toml` supplies paper identities.

Properties that shape the workflow:

- Every subcommand reads from an **immutable committed tree**
  (`--source-ref`, typically `HEAD`), never the worktree. Commit the
  authority first, including rebuilt PDFs.
- `materialize` writes a new repository only into an absent path; `sync`
  refreshes an existing **clean** mirror and refuses path deletions and
  README/Zenodo metadata loss unless explicitly acknowledged.
- `plan` and `audit` scan the exported blobs for private-repository coupling:
  task/lane IDs in file names or content, internal process files, private
  paths. **`sync` and `materialize` hard-refuse while any finding is
  unresolved.** The fix is renaming or cleaning the offending files in the
  authority (a coordinated change across manifests, verifiers, README, and
  manuscript prose), not masking the scan.
- `verify` checks a mirror's tracked tree against its export manifest.

Sequence for an ordinary refresh:

```sh
cd ~/src/othello
python3 papers/scripts/export-paper-repos.py plan  --source-ref HEAD
python3 papers/scripts/export-paper-repos.py audit --source-ref HEAD --repository <name>
python3 papers/scripts/export-paper-repos.py sync  --source-ref HEAD \
  --repository <name> --root ~/src/math-papers/<name>
```

Except for the `clebsch-rigidity` notation check below, after a sync
replay the paper's own release gate inside the mirror (its
verification README gives the command; supply the pinned Lean package
checkout where required) and require agreement with the authority's release
identity before the result is called synchronized. Agreement means the
recorded hashes match, including the canonical release-surface hash, not
merely that the mirror's gate passes. Run that gate on a clean tree, confirm
the tree is still clean afterwards, and confirm the mirror's tracked PDF equals
the authority's byte for byte.

For a notation-only refresh of `clebsch-rigidity`, run
`python3 papers/scripts/check_clebsch_metadata.py` from the monorepo root
after the guarded sync and export verification. A pass carries forward the
fully verified release identity for this metadata refresh. Record the
baseline and current commits and describe the result as an identity check.
Only `notation/symbols.tex`, `visual_proof/notation.json` and the corresponding
exporter-generated provenance and manifest updates qualify. Continue to
audit the maps against the rendered Reader or guide. The check does not
certify the meanings of symbols.

If the mirror differs from its expected export, resolve that mismatch
first. For any change outside this narrow scope, including changes to
the guide itself, use the full release gate above. Updating the trusted
baseline requires a successful full replay and review of the new identity.

Two refusals have no tool-side workaround and must be resolved deliberately:

- **Renames read as deletions.** `sync` refuses to remove tracked mirror
  paths, and a rename in the authority leaves the old names orphaned
  downstream. Reconcile them in the mirror with an explicit `git rm` commit
  made *before* the sync, so the removal is separately reviewable in the
  mirror's history rather than buried inside a content refresh. Never delete
  mirror files as a side effect of a sync, and never add exclusions or
  rewrites to `papers/repositories.toml` to make a refusal disappear.
- **Mirror-only files drift.** Anything tracked downstream but absent from
  the authority blocks every future sync and silently rots — a pin manifest
  left only in a mirror will keep naming superseded commits. The fix is to
  move the file into the authority so the exporter carries it, not to delete
  it downstream. Keep every pin that describes the paper's formal artifacts
  in the authority for this reason.

### GitHub Pages and PDF links

Always link public PDFs in our repositories through
`https://tavisrudd.github.io/<repository>/<path-from-export-root>.pdf`.
This applies to papers, companions, appendices, guides, linked images and
the portfolio catalogue. Use the registered GitHub name and the exact exported
path, including any subdirectories. For example,
`https://tavisrudd.github.io/sym5-fano-selmer/sym5_fano_selmer.pdf`.
Avoid relative PDF links, GitHub `blob` previews and raw download URLs.
For an individual plate append `#page=N` to the PDF link, counting the cover
as page 1. Keep PNG sources relative. Follow `notes/visual-proof-design.md`.

Link a related paper by title to its GitHub repository landing page.
Keep links to specific historical versions on the corresponding tag or commit.
In paper documentation reserve DOI links for badges, initial releases and
citation blocks. Preserve those blocks during link changes.

#### New repository checklist

- [ ] Before export, check the link paths against the planned public tree.
  Register each manuscript in `papers/summary/ABSTRACTS.md` and each guide in
  `papers/summary/GUIDES.md`. Run `python3 papers/scripts/check_summary.py`.
  The Pages helper discovers PDFs from those two files.
- [ ] Verify the exporter generated a tracked, empty `.nojekyll` at the
  mirror root and included it in `export-manifest.json`. The marker disables
  Jekyll processing. Pages activation is a separate GitHub setting.
- [ ] After Tavis creates the public repo and pushes `main`, preview from
  the monorepo root with `python3 papers/scripts/paper-pages.py <repository>`.
  Use the registered name for every command. Omitting it selects the full
  active paper registry. Preview and `--apply` skip sites recorded in each
  checkout's `.git/paper-pages-enabled`. The cache has no expiry. Use
  `--refresh` to reconcile configuration changes made on GitHub. `--check`
  always checks live and updates the configuration cache.
- [ ] If the preview says `would-enable`, give Tavis the exact command
  `python3 papers/scripts/paper-pages.py --apply <repository>` for the handoff.
  He can also select **Settings → Pages → Deploy from a branch → main → /
  (root)**. The command uses a fine-grained token with Pages and Administration
  write access, checking `PAPER_PAGES_TOKEN`, then `GH_TOKEN`, then a hidden
  prompt. Never put a token in a command line, report or commit. The helper
  preserves existing sites. Check their serving paths before relying on them.
- [ ] After deployment, run
  `python3 papers/scripts/paper-pages.py --check <repository>`. The check
  tests the PDF content type and file signature for catalogued URLs.
  Check any additional PDF links separately. For new or changed files compare
  the downloaded bytes with the verified mirror PDF and test plate fragments
  in a browser. Report pending activation or deployment explicitly.

### Release versions and DOIs

The author publishes each mirror revision as a GitHub release, and Zenodo's
GitHub integration stamps the DOI version from that release. Tags increment
the minor number for content rounds (`v0.2.0`, `v0.3.0`, ...) and the patch
number for small fixes such as an abstract revision (`v0.6.1`). README badges, citation lines, the papers index and the portfolio summary always
use the all-versions (concept) DOI, which resolves to the latest release; never
a version DOI. The only permitted version DOI for the paper itself is the
immutable v1 record beside the top concept badge (`· Originally published
YYYY-MM-DD ([10.5281/zenodo.<V1_ID>](https://doi.org/10.5281/zenodo.<V1_ID>))`)
and the matching `[first release YYYY-MM-DD]` link in the portfolio summary.
Never add a `Version DOI` badge, never list the paper's own version DOI in its
`Citation` section or body (subsequent releases make it stale), and remove any
pre-deposit disclaimer (`"No archival DOI is claimed..."`, `"creates no deposit
or DOI"`) as soon as a Zenodo record exists. Check with
`curl -sL https://zenodo.org/api/records/<id>` and compare `conceptdoi` (and
walk `links.versions` with `size=25` to verify true v1). Since 2026-12-06 (Tavis) the supervisor creates the
lightweight, unsigned `vX.Y.Z` tag on the mirror commit as part of each export;
pushing tags, GitHub releases and Zenodo deposits remain the author's.

Before every sync, check that each file listed in a verification
`SHA256SUMS` is tracked in the authority (`git ls-files --error-unmatch`): the
repository `.gitignore` drops `papers/**/*.out`, so a manifest-listed `.out`
can pass the authority's gate from an untracked local copy and then fail in
the mirror. Force-add it in the authority first.

## The portfolio summary

Run `python3 papers/scripts/check_summary.py` at the repository root to
recount the portfolio and check the catalogue, abstracts, navigation, DOI
links and Mermaid map against the active paper repositories. Give every
manuscript its own map node, including companions with separate abstracts.
Use the repository name with hyphens changed to underscores as its node ID.
For a repository with multiple manuscripts append `__` and the similarly
normalized PDF stem to each ID. Review the subject assignments and rendered
diagram separately. The checker compares the recorded categories.

Keep `papers/summary/GUIDES.md` in step with each new visual companion.
Link the guide PDF and its manuscript, including secondary guides, using
the [Pages URL rules](#github-pages-and-pdf-links). The summary's own guides
use `https://tavisrudd.github.io/math-papers-summary/guides/<slug>/guide.pdf`
and its atlas uses `https://tavisrudd.github.io/math-papers-summary/atlas/atlas.pdf`.
Keep the summary's root `.nojekyll` tracked and check these URLs directly.
The summary is outside the paper helper's registry. Run
`python3 papers/scripts/check_summary.py --refresh` to recompute the
portfolio header and refresh existing DOI and deposit fields from the
paper READMEs. The command validates the proposed changes before writing.
Keep dates of specific mathematical revisions attached to their historical
citations. The refresh does not advance them to the latest release.

`papers/summary/` is the authority for the public portfolio summary published at
`~/src/math-papers/math-papers-summary`. Edit it there and nowhere else; the
mirror is downstream like any other. Every paper export updates the summary
authority (the paper's row and abstract) when the abstract or status changed,
commits it, then copies it over the mirror and commits there.

It is **not** carried by `export-paper-repos.py`. The registry requires every
repository to claim at least one paper id from `lean/trust/papers.toml`, with
the id's registered directory equal to the repository source, and the summary is
not a paper. Until the exporter grows a non-paper repository kind, refresh the
mirror by copying the authority tree over it and committing there — one way,
authority first, never the reverse. Do not give the summary a borrowed paper id
to get it past the check: that would make a real paper's identity name a
directory it does not live in.

Because no tool checks it, the summary is the one surface where a claim can
drift out of agreement with the paper it describes without anything failing.
The rule that keeps it accurate is in `literature-audit-conventions.md`
\S "Novelty text has one home": every novelty or priority sentence here quotes a
ledger row rather than restating it.

### Paper paths on the summary site

A paper's pages live at `paper/<alias>/`, with `read/` and `proof/` below it
when it has a Reader. The alias is the repository name. A further manuscript in
the same repository uses its own PDF name. `papers/scripts/paper_routes.py`
derives the alias from the Pages PDF link in `ABSTRACTS.md`, so a change of
title never moves a page. Published aliases are permanent. If one must change,
add the old alias to `papers/summary/paper-redirects.json` and rebuild.

That table also holds the former title paths. The site build writes a
forwarding page for each, keeping the query and the theorem fragment. Never
delete an entry, since people have shared those links.

## Lean export for a paper: finitegeom, certificate package, release chain

This is the full chain that takes a validated Lean change from the authority
tree to a paper's pinned public formal artifact. Stop at any guarded refusal;
never hand-compose a replacement step.

### 1. Validate in the authority

Edit under `lean/RelativeConicArcs/...`, elaborate through the guarded entry
points, rebuild the owning aggregate gate, and refresh the tracked axiom
audit from the gate elaboration's standard output, all per `lean/AGENTS.md`.

### 2. Extract the trust fact

The area exporter consumes a generated fact for the export gate:

```sh
python3 lean/scripts/lean-trust-extract.py plan --area <area>
python3 lean/scripts/lean-trust-extract.py run --unit <Gate.Module>
```

Extraction needs a quiet Lean worktree (foreign modified paths block it) and
the owning build window. Commit the generated
`lean/trust/facts/<gate>.json` — the exporter reads the registry
(`lean/trust/areas/*.toml`) and the fact from the source **commit**, not the
worktree.

### 3. Area-export onto finitegeom

```sh
python3 lean/scripts/lean-area-export.py \
  --config lean/trust/export/<area>.toml \
  --source-commit <othello-commit> --finitegeom-commit <finitegeom-commit> plan
python3 lean/scripts/lean-area-export.py ... run --workdir <disk-backed-dir>
```

`run` materializes the candidate twice, requires byte-identical repeats, and
verifies module identity, manifest completeness, and terminal/axiom-audit
agreement. Re-exporting an area finitegeom already adopted is supported: the
configured README bullet is inserted only when it is absent, so a README that
needs no other change simply drops out of the delta. The forward-delta gate enforces **containment**: every changed
path must be planned, while planned files whose bytes finitegeom already
carries are reported as unchanged rather than refused. Copy the printed delta
into `~/src/lean/finitegeom` with no hand edits, validate the export gate
there through the guarded runner (`--lean-root`/`--root` select the finitegeom
package), and adopt it as one ordinary forward commit. Publishing that
finitegeom revision is the author's decision. Paper bridges resolve finitegeom from
the public remote; certificate packages do not resolve it.

### 4. Re-pin the paper bridge

In the paper-bridge checkout, after the finitegeom revision is published:

1. Update the bridge's finitegeom pin. Do not change the frozen certificate pin
   unless certificate source deliberately changed and its replacement artifact was
   sealed.
2. Rebuild only the cheap compatibility and paper-interface targets through the
   guarded queue, requiring the exact certificate cache and forbidding source fallback.
3. Refresh the bridge's axiom audit and release identity.

For a replay with explicit local source roots, the exported verifier must check
the dependency lock before installing or using source symlinks. Lake's Git
dependency replacement can recursively delete the target of a stale symlink.
The current bridge exporter rejects stale direct pins and Git source symlinks
before invoking Lake. Refresh older bridge exports before using this mode.
If a lock needs updating, unlink the affected dependency symlink itself first,
preserving its target, then use the guarded lock-update entry point. Do not
run a Lake dependency update through an authority symlink.

Bridge elaboration uses a temporary artifact directory assembled from the two
sealed source manifests. This prevents obsolete cache namespace directories
from hiding the other package's modules; it neither rebuilds certificates nor
cleans either source package's cache.

A finitegeom, paper, prose, manifest, or release change never rebuilds or reseals a
certificate package. A certificate cold build is a separately approved operation
after its full source, generated-prose, namespace, and dependency audit.

### 5. Run the paper's release chain

In the paper root, per its `verification/README.md`:

1. Update the manuscript's pin block (package commit, finitegeom commit, gate
   digest) and the pinned commits in `verification/build_trust_manifest.py`.
2. Regenerate the statement identity and the trust manifest (set
   `CLEBSCH_LEAN_ROOT`-style variables to the package checkout as the README
   directs).
3. **Refresh the tracked PDFs** through the paper's own manuscript checker in
   update mode (for Paper I,
   `nix develop --command python3 verification/check_manuscript_build.py --update`)
   and visually inspect the changed pages. Do not build by hand: that checker
   pins `SOURCE_DATE_EPOCH` to make the build byte-reproducible and then
   requires the tracked PDF to equal a fresh build exactly, so a hand build
   without the pinned epoch is rejected. That equality is what detects a stale
   tracked PDF — a paper whose gate lacks it will certify a manuscript edit
   whose PDF was never rebuilt.
4. Commit the clean release surface, run the aggregate release verifier with
   `--update-output`, rerun the trust-manifest builder to record the new
   certificate hash, commit, and finish with the clean-source release run.

### 6. Synchronize the standalone paper mirror

Only after the authority chain is green, export with
`export-paper-repos.py sync` as above and replay the release gate in the
mirror.
