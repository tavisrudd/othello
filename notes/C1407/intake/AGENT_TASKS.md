# Agent implementation plan

## A. Pin sources and assign owners

1. Check out the actual repository. Record `git rev-parse HEAD`, tracked status and release metadata; compare with the provenance in README of this packet. Identify any changes since the audited source. Do not edit a released tag in place.
2. Literature agent: P0 theorem/equation verification and attribution, then Post–Simmer and soft-confinement theorem comparison, then Kuramoto census priority check. Deliver `literature-audit.md` in the working branch with verified metadata, primary links, version dates, exact theorem references, hypotheses and remaining uncertainties.
3. Analysis agent: resolve TECHNICAL_REVIEW T1–T6, cross-check all constants and convergence scope. Deliver explicit proof edits or mark unresolved technical questions. Do not replace a gap with an unverified citation.
4. Algebra agent: T7 and switching-equivalence literature. Re-run exact census verification and maintain multiplicity conventions.
5. Editorial agent: integrate verified prose from `patches/related-work.tex`, adapt to existing notation and citation macros. Add bibliography items only once, verify metadata, integrate priority clarifications into abstract/overview/portfolio descriptions. If another theorem directly subsumes a claim, adjust theorem attribution and proof strategy, not just references.

These roles can overlap. They are not new background tasks launched by this packet.

## B. Minimum manuscript diff

- Introduction: explicit Moessner–Chalker equation-level threshold comparison; Hsu and sticky Brownian resistance precedents; graph-like-space and singular asymptotic context, concise rather than a bibliography dump.
- General theorem: exact hypotheses; power versus log regimes; limit normalization; no priority language about the threshold itself.
- Section 8: cite appropriate weighted Hardy and resolvent methods; implement verified proof polish; preserve stationary finite-dimensional scope. Decide whether fixed-radius clarification is justified.
- Algebraic appendix: related Kuramoto literature and exact nongeneric contribution.
- Abstract, main/illustrated variants, repository README, `math-papers-summary` overview and abstracts where appropriate: consistent qualified claims. Do not let a promotional summary imply a stronger theorem than the paper.
- Update provenance, source/formal/import registries and evidence ledger using the repository's supported generation mechanism. Bibliographic context is not a formal proof dependency. If proof content changes, regenerate affected artifacts according to repository conventions.

## C. Acceptance and build tests

Inspect the checked-out README, Makefile and verification scripts for exact command names and prerequisites. Suggested commands observed in the reviewed verification documentation (verify against checkout):

```sh
git status --short
python3 verification/verify.py --check
make verify-sources
python3 lean/verification/check_formal_artifact.py --source-only
```

Run the repository's actual full build and verification targets, including Lean compilation where the toolchain is available, the algebraic census, exact identities, and verification manifests. Build both standard and illustrated PDFs if both are supported. Inspect rendered figures, cross-references, bibliographic links, overflow warnings and unresolved citations. Do not substitute a source-only check for a Lean recompile; report separately. If any target is unavailable or named differently, use the actual documented command and record the reason. These commands were not executed in preparing this packet.

## D. Required audit gate before release

| Gate | Evidence |
|---|---|
| Moessner threshold attributed | D=1,S=0,M=d−1 correspondence visible in main text |
| Direct network antecedents | Hsu and Holmes-Cerfon equations/theorems compared accurately; public dates verified |
| General theorem scope | Hypotheses and limiting claims consistent across abstract/body/README |
| Possible subsumption | Written Post–Simmer / related theorem comparison or explicitly unresolved status; no unsupported firstness |
| Proof presentation | Each T1–T7 issue closed with a source location, or identified as an unresolved issue |
| Verification | Build/check logs, regenerated manifests where applicable, no inflated formal claims |
| Release | Revision date, meaningful changelog and old release preserved; no backdating |

If substantive proof gaps remain, state them in the repository and do not upgrade the claimed theorem. If only the open literature questions remain, release the more conservative text without broad priority claims. A successful revision need not resolve all possible novelty questions; it must not conceal them.

## E. Optional separate branches

`FOLLOWUPS.md` contains a marginal four-spin benchmark and kinetic-vs-equilibrium statistical identifiability. Put these on separate research branches and independently verify proofs and literature. The immediate revision should not be blocked by these explorations.
