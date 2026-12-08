# Correction and version register

## Incorporated in the active dossier

### Packet 06 — red-team R4 (corrected manuscript, 8 December 2026)

`packets/exceptional_descent_packet/manuscript.tex` and `.pdf`, Lemma 5.1: the exact determinant-one criterion is unchanged. For an arbitrary determinant coset, the only obstruction is the singleton {1} when neither 3 nor 5 divides ell−1. The narrower power-of-two characterization applies under the explicit 6-smooth index hypothesis. The preceding joint-image application has that hypothesis. The original wording, read outside that setting, could fail (ell=23). The active lemma now states both versions and its proof explicitly invokes the index hypothesis. The PDF was rebuilt from the amended TeX; the README and AUDIT identify the correction. Numerical scripts and certificates were not modified. `provenance/corrections/packet06_manuscript.diff` is the exact textual change. The original archive remains in `provenance/original_archives/` and the historical audit remains unchanged. Active component checksums were regenerated only for this amended component.

### Packet 08 — red-team R5 (corrected before the archived release)

The released TeX, PDF and `dyadic.py` cover the full valuation interval −6 <= v(x) <= v(b)+6 and use the strict Hensel threshold outside it; uncertain cancellations are retained. The conservative survivor counts and rank bounds 2 and 3 are unchanged. The earlier exploratory incomplete interval is not distributed as active code. This release is preserved byte for byte. See Packet 08's AUDIT.md for the detailed correction and dependency analysis.

## Historical limitations retained (not silently promoted to results)

- R1: degree-bounded isogeny escape is invalid without stronger control of the exceptional locus. The counterargument is in the red-team report.
- R2: nonzero local target/functional is not nonzero evaluation on an actual cycle. Packet 05 remains open at the fixed-line sums. No new geometric nonvanishing asserted.
- R3 and R6: the limits of primitive-cycle, Selmer and L-function claims, and effectivity hypotheses are not replaced by successful replays. Consult the original audit for exact finding labels and scope.
- Packet 07's later six-residue result and five-million bounded sieve are used instead of exploratory earlier counts/bounds. Earlier packet certificates retain their original scope.
- Packet 01 has a separately accessible loose PDF with a different byte hash but identical extracted text to the audited archive PDF. The canonical version here is the exact audited archive member (paired with its own TeX and manifest), not that loose copy.

## Evidence preservation

Original archive snapshots, component manifests and historical audit logs are retained. No correction is applied retroactively to the historical evidence. The audit's line ranges refer to the source versions pinned in its `input_archives.sha256`; for Packet 06 use the original archive for exact historical line locations. No new mathematical proof or literature audit was performed in making this consolidated edition.
