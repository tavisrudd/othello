# C1445 · skewness-distribution v0.8.0

12 December 2026. Local release candidate only. Authority 0124a081a. Standalone v0.8.0 at 68cbfd6, portfolio d4bb601. No push or deposit. The public scope covers seven observations. The separate work on weighted algorithms and C1449 remains private.

## What to lead with

Among integral isometries, matching a monodromy word modulo 30 is necessary and sufficient for matching at every modulus, allowing the word to change. The index is 480. At three and five the words must give the same permutation, even after their signs match. The last two plates show this on three letters and explain why seven drops out of the level.

Theorem 16.1 gives the complete simultaneous image. Corollary 16.2 characterizes all finite solvable congruence quotients. Section 17 derives every reduction index and gives the involution in Corollary 17.4. The determinant-one monodromy group and the determinant-one integral congruence closure have exactly the same matrix images, yet only the former is separated by its odd-order finite quotients. All proofs are by hand. See `2026-12-12-adelic-closure.md` and `2026-12-12-ambient-indices.md`.

## Reviews and positioning

- A separate review verified the new binary rows, order counts, and supported perfect subgroups in the solvable-quotient argument. The cold manuscript read verified §§16–17 and caught the false possible antecedent of “its” in the abstract. That reader supplied the involution witness. Its norm and parity calculations were rechecked and the consequence is now a corollary.
- Two blind PDF comparisons of 6bfa92004 and c82a15932 independently selected the latter. The arithmetic reader reported 98% confidence, the adjacent probability reader 95%. Both accepted the two new plates. Final changes restored a mention of moments, defined monodromy, explained the negative-unit reflections, and clarified the local square root and 60 versus 12 count. The numbers are subjective reader confidence.
- Bounded comparison in `2026-12-12-adelic-audit.md`, one complete reading and nine partial PDF readings across 23 search sets. The opening of §16 cites both comparisons and distinguishes the sources of the two permutation actions. No priority claim. No change to a novelty verdict.
- Standard disclosures unchanged. Matched the exact body against both conference-noise-metastability and sym5-griffiths-density in TeX and READMEs. Author, license and citations retained. Authority and portfolio abstracts and Zenodo description agree.

## Verification

Source `make update` and `make check` passed. Inspected the two new plates including grayscale and the new text pages. The authority export plan contained 38 files, audit zero findings. Applied a forward content refresh and a separate metadata refresh. The standalone `make check` reproduced the article, companion and nine pages. All nine README images resolve. The exporter verified 41 tracked files. Replay from Othello with `python3 papers/scripts/export-paper-repos.py verify --root ~/src/math-papers/skewness-distribution` while the mirror remains at this tag.

- Export SHA-256 `15ca2537c5b09af02693fea8a97ca9a55632d93225ce50811353b5aef25989a6`.
- Article SHA-256 `7665c01b5e9a20ccaf32527521aef3f13ea597d17cb26d3161c0090f04b9601d`.
- Visual companion SHA-256 `fe8b4a9fd643b4d88905fe04b5072f05a93295c0e62e8ff7fcb0ae4ac1ee1db4`.

## Mystery ledger · ej + tt

- Settled. Matching all signs still costs a factor three. The two signed permutation actions at five provide different candidate quotients. Only the plane is matched.
- Settled. The least global level does not determine every projection index by taking a greatest common divisor. The visible spinor rows explain the variation. The modulus-two exception for the determinant-one groups is explicit.
- Settled. Passing all the congruence tests can lose odd-order separation. An involution acts on a set of 15 cosets and fixes at least one.
- Open outside the release. Thinness at eight needs a different argument. No result on that question here.
