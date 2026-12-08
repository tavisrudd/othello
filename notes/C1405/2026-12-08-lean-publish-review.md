# C1405 — publish-readiness review of the Lean companion of `conference-noise-metastability`

**Date:** 2026-12-08. **Scope:** review only; nothing under `papers/` or `lean/` was edited and
nothing was committed. Reviewed at `othello` HEAD `8bd9c9cb3` (paper tree identical to `5ccc45210`,
clean). Standards applied: `lean/AGENTS.md`, `notes/formal-annotation-conventions.md`,
`notes/research-reproducibility-conventions.md`, `notes/export-and-mirror-conventions.md`,
`papers/style-guide.md`. The namespace `TavisRudd.Papers.ConferenceNoiseMetastability` is a fixed
author decision and is not reviewed.

Paths below are relative to `papers/conference-noise-metastability/` unless they start with
`notes/`, `lean/` (the repo guide) or `~`.

## Verdict

The trust statement in the authority tree is accurate where it is machine-gated, and the Lean
meets the repository standard for what it claims. Publishing needs no new Lean and no Lean
rebuild. It needs one README row corrected and the standalone mirror synchronized, because the
mirror still carries the superseded companion and a scope sentence the Lean does not deliver.

## What the Lean proves

`lean/TavisRudd/Papers/ConferenceNoiseMetastability/OrderTenMatrix.lean` defines the integer
matrix `orderTenConference : Fin 10 → Fin 10 → Int` and the six sign vectors
`binaryEigenstate : Fin 6 → Fin 10 → Int`, and proves by `decide`:

| Terminal                                  | Statement                    |
|-------------------------------------------|------------------------------|
| `orderTenConference_diag`                 | `C_ii = 0`                   |
| `orderTenConference_symm`                 | `C = C^T`                    |
| `orderTenConference_sq`                   | `C^2 = 9 I_10`               |
| `orderTenConference_mul_binaryEigenstate` | `C s_a = 3 s_a` for each `a` |
| `binaryEigenstate_gram`                   | `V^T V = 12 I_6 - 2 J_6`     |
| `binaryEigenstate_outer`                  | `V V^T = 6 I_10 + 2 C`       |

Correspondence with the manuscript, checked by reading both:

- The matrix matches `body.tex:30` (apex joined positively to all cells; cells sharing a row or
  column positive, otherwise negative).
- The vectors match `body.tex:34`, including orientation `s = (r_1, r_2, r_3, -c_1, -c_2, -c_3)`.
- The identities are `C^2 = 9I` and the first and third identities of `eq:simplex`
  (`body.tex:35-37`).

These are the setup facts stated before `thm:graph` and used by its proof. No clause of the
theorem's own conclusion is formalized: not the fifteen circles, not the inclusion of quadrature
combinations in the ground-state locus, not the converse classification, not the intersection
statement, not the Betti number, not the energy value. There is no complex phase, torus, or
energy function in the package, and no lemma relating the bespoke fold sums `sumFin10`/`sumFin6`
to Mathlib `Matrix` (no Mathlib module is imported at all). So the formal statement is a finite
set of premises of `thm:graph`, not a weakened form of the theorem.

## Build and axiom evidence

- Guarded run `~/.cache/othello-lean-build/run-20261208-213137-315f70e4` (this review, cores
  `20-23`, `single` profile): all three targets `skipped-current`, aggregate `gate-passed`. The
  committed sources are therefore the sources the existing artifacts were built from. The earlier
  run `run-20261208-211938-b9ffdf51` did the actual build.
- `python3 lean/verification/check_formal_artifact.py --axiom-log <run>/logs/aggregate-no-build.log`
  passes: every terminal reports exactly `[propext, Quot.sound]`, matching
  `lean/verification/expected_axioms.txt`.
- `python3 lean/verification/check_formal_artifact.py --source-only` passes.
- `python3 verification/verify.py --check` passes (manifest hashes current).
- `python3 papers/scripts/export-paper-repos.py audit --source-ref HEAD --repository
  conference-noise-metastability` reports `findings=0`.
- No `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `opaque`, `implemented_by` in the
  sources (checker-enforced and confirmed by reading).

## Question 1 — do the trust statements match the Lean?

Accurate and mutually consistent:

| Surface                                  | Says                                                        | Assessment |
|------------------------------------------|-------------------------------------------------------------|------------|
| `body.tex:41-42`                         | `thm:graph`: `\coverage{fragment}`, six terminals           | matches `claims.json`; names resolve |
| `body.tex` other nine environments       | `\coverage{absent}`, no `\lean`                             | correct |
| `body.tex:496-497` (Computational verification) | SymPy bundles and replays only; no Lean claim         | correct; the manuscript makes no formal claim |
| `lean/verification/claims.json:10-27`    | fragment; caution lists what is not formalized              | correct, one loose parenthetical (finding 4) |
| `lean/verification/expected_axioms.txt`  | `propext, Quot.sound` for each terminal                     | matches the kernel report |
| `lean/README.md:25-53`                   | snapshot; what is and is not certified                      | correct and appropriately narrow |
| `verification/README.md:34`              | same snapshot                                               | correct |
| `verification/evidence.json:6`           | "core C^2, C V = 3 V, Gram, and outer-product identities are also kernel-checked in Lean" | correct |
| `verification/dependency-graph.dot:9`    | `thm:graph` tooltip `fragment`                              | matches; regenerates identically |
| `verification/EVIDENCE.md`, `verification/evidence_manifest.json` | silent on Lean                     | acceptable; nothing false |

Findings:

1. **Stale public mirror (overclaim in the published copy).**
   `~/src/math-papers/conference-noise-metastability` (tags through `v0.1.6`) still tracks the
   superseded `lean/ConferenceNoiseMetastability/OrderTenMatrix.lean` and a `lean/README.md` whose
   "Scope and trust boundary" says the package "targets" pair-cut spectra, the `K_5` incidence
   quartic and the six-mode dodecahedral graph. No Lean covers those. The mirror has no
   `claims.json`, no axiom audit, no `lake-manifest.json`, no annotation registries, and its
   `verification/README.md` and `evidence_manifest.json` differ from the authority.
2. **Root README row is stale and imprecise (underclaim plus missing boundary).** `README.md:33`
   reads "Paper-local Lean 4 companion (`lean/`, pinned `v4.36.0`) | base definitions
   (`OrderTenMatrix.lean`) | `lean/README.md`". It describes the superseded package: it omits
   that six identities are kernel-checked, and it does not say that no theorem statement of the
   paper is formalized. This is the one trust surface a reader meets first and it is not gated
   by the checker.
3. **`fragment` is the loosest admissible reading for `thm:graph`.** The conventions define
   `fragment` as a strictly weaker Lean statement; here Lean proves premises of the proof and
   nothing of the conclusion. The label is acceptable because `claims.json:24` and
   `lean/README.md:28-34` both spell out the boundary, and `absent` cannot carry terminals. Any
   surface that repeats the word must carry the same boundary; finding 2 is the one that does
   not.
4. **Loose parenthetical in the caution.** `lean/verification/claims.json:24` says the Gram and
   outer-product identities are "implying linear independence of any five columns". That
   implication is true but is not derived in Lean. Reword to "from which the manuscript deduces"
   or drop the parenthetical. The `cautions` field is outside both digests, so the edit needs no
   digest refresh.
5. **`lean/README.md:3` says "Mathlib-only Lean 4 package".** No source imports Mathlib; every
   proof is core Lean. `lean/lakefile.toml:4-7` still requires Mathlib, so a reader fetches it
   to check six core-only theorems. Accurate wording: "Lean 4 package (Mathlib pinned as a
   dependency; the present modules use Lean core only)".
6. **Private ledger omits Lean.** `claim-ledger.md:15` (`thm:graph` row) lists only the SymPy
   bundle, although `claim-ledger.md:3-7` calls itself the single authoritative home for
   theorem-to-evidence mappings. The file is excluded from export (`papers/repositories.toml`),
   so this is an internal underclaim, not a public one.

## Question 2 — does the Lean meet `lean/AGENTS.md`?

Met:

- Module header (`OrderTenMatrix.lean:1-26`) names the objects, lists the terminals, states the
  checking method (kernel reduction, exhaustive over `Fin 10`/`Fin 6`) and the trust boundary.
- Every definition and theorem has a self-contained docstring that agrees with its elaborated
  statement.
- Names are mathematical; no task, lane, date, or workflow vocabulary in names, paths or prose;
  no novelty language; no strength-bearing names.
- No `sorry`, `native_decide`, or custom axiom; axiom audit module covers every terminal;
  expected axioms match.
- Toolchain pinned (`lean/lean-toolchain`), Mathlib pinned by commit in `lean/lakefile.toml`,
  transitive revisions pinned in the tracked `lean/lake-manifest.json`, Nix shell locked.
- Export audit on the committed tree is clean.

Not met, or weak:

7. **Status prose in the artifact README.** `lean/README.md:17` ("Interim coverage status"),
   `:19` ("early partial formal companion"), `:27` and `:36` ("currently"). The guide bans
   forecast and status wording in the referee-facing artifact; a limitation must be a precise
   restriction with no plan implied. Retitle to "Coverage" and state the restriction in the
   present tense without "interim", "early", "currently".
8. **`PaperInterface.lean:6-8`** says it exports "finite algebraic and combinatorial terminals
   backing" the paper. There are no combinatorial terminals, and "backing" the paper is broader
   than six matrix identities. Fixing it changes a `.lean` file and so needs a rebuild; leave it
   to C1405, which rewrites this header anyway when modules are added.
9. **No correspondence lemma.** Nothing ties the formal objects to the paper's statement beyond
   docstrings: no `Matrix` bridge, no energy, no unit-modulus vectors. For the six identities
   the docstring-level correspondence is adequate and was checked above. For `thm:graph` itself
   there is no correspondence to state because the theorem is not formalized. This is the
   content of C1405 Stage 4, not a defect of the present claim.
10. **Reproduction instructions are thin.** `lean/README.md:80-84` gives only the static check,
    written as `python3 lean/verification/...` without saying it runs from the paper root, and
    gives no instruction for reproducing the axiom report against `expected_axioms.txt`. The
    reference companion (`papers/cubic-stabilization-m1/lean/README.md`) is no more explicit, so
    this is house practice, not a regression.
11. **The root README row and the private ledger are outside the gate.**
    `check_formal_artifact.py` pins the snapshot sentence in `lean/README.md` and
    `verification/README.md` only, which is how findings 2 and 6 drifted.

## Question 3 — blockers versus C1405

### Minimum to publish with a correct trust statement

A. **Fix `README.md:33`** (finding 2). Suggested row, three cells:

   - Claim: `Lean 4 companion (lean/, Lean v4.36.0): integer matrix identities for the order-10
     matrix and its six binary eigenstates ($C_{ii}=0$, $C=C^\top$, $C^2=9I$, $CV=3V$,
     $V^\top V=12I_6-2J_6$, $VV^\top=6I_{10}+2C$)`
   - Status: `kernel-checked by exhaustive finite reduction; axioms propext, Quot.sound. Partial:
     these are the setup identities of §2; no theorem statement of the paper is formalized`
   - How to check: `lean/README.md`

   The root README is not in `verification/evidence_manifest.json`, so no hash refresh is
   needed. Do not touch the "AI assistance" block.

B. **Synchronize the mirror** (finding 1), per `notes/export-and-mirror-conventions.md`: commit
   the authority first; in the mirror make an explicit `git rm` commit for
   `lean/ConferenceNoiseMetastability/OrderTenMatrix.lean` before the sync (the exporter reads a
   rename as a deletion and refuses); then `export-paper-repos.py sync --source-ref HEAD`; replay
   `python3 verification/verify.py --check` and `make verify-formal` inside the mirror; confirm
   the tracked PDFs are byte-identical. Tagging follows the usual rule; pushing and the release
   are the author's.

### Cheap, same edit, not blocking

C. Reword `lean/README.md:3` (finding 5) and remove the status words at `:17`, `:19`, `:27`,
   `:36` (finding 7). Keep the "Checked coverage snapshot" sentence at `:25` byte-identical or
   the gate fails.
D. Reword the parenthetical in `lean/verification/claims.json:24` (finding 4).
E. Add "run from the paper root" to `lean/README.md:80-84` (finding 10).

After A and C to E: rerun `python3 lean/verification/check_formal_artifact.py --source-only` and
`python3 verification/verify.py --check`. None of A to E touches a `.lean` file, a manuscript
statement, or a hashed evidence file, so no Lean rebuild, digest refresh, or PDF rebuild follows.

### Can wait for C1405

- `PaperInterface.lean` header wording (finding 8).
- Correspondence to the paper's objects and upgrading `thm:graph` (finding 9; Stage 4).
- Dropping or actually using the Mathlib dependency (finding 5, structural part).
- Adding the Lean locus to `claim-ledger.md:15` (finding 6) and extending the gate to the root
  README row (finding 11).
- A tracked axiom-audit log or documented audit command (finding 10).

### Cannot wait

Only A and B. Everything else leaves the published trust statement correct.

## Not run, not checked

- No clean-clone replay of the Lean package and no build inside the mirror.
- The manuscript's mathematics, the SymPy bundles' content, and the mandatory blocks were not
  reviewed.
- The mirror's remote state (whether `v0.1.6` is pushed) was not inspected.
