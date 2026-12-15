# Research session packet

## Purpose and status

This packet collects the research developed in this session: the significance question about limited-independence leakage, the search for a broader classification, the resulting manuscripts and red-team corrections, cross-field constructions, and the final local–global research directions.

It is a research synthesis and working archive, not a verbatim chat transcript. The technical manuscripts and their explicit hypotheses govern the mathematical claims. “Proved” below means an argument is supplied and internally reviewed; it does not mean external peer review, formal verification, or established priority.

## Reading order

1. `SESSION-SYNTHESIS.md`: the trajectory, central results, limitations and research priorities.
2. `01-leakage-costs/manuscript.pdf`: control cost, spectral realization and asymptotic constructions.
3. `02-classification/classification.pdf`: logical-group filtrations, ultrametrics and structural classification.
4. `03-quantitative-certificates/certificates.pdf`: fourth moments, correlated codes, biased marginals and diagonal winding.
5. `04-cross-field-bridges/cross-field-bridges.pdf`: golden-projector moment reconstruction, a logical-gate realization, sixth moments, improved overhead and four additional bridges.
6. `05-local-global/RESEARCH-LEADS.md`: the final five directions, with established inputs distinguished from proposed transfers.

Every manuscript directory includes its TeX source, verification programs, recorded results and internal review record. Historical nested companion copies are retained where the original package expects them. The top-level numbered directories identify the principal versions.

## Reproduction

Run `python3 verify_packet.py` from this directory to check every packaged file against `MANIFEST.json`. This validates packaging integrity, not mathematical correctness.

For mathematical checks, follow each manuscript's README and requirements file. The cross-field script requires NumPy and SymPy. The earlier construction checks also use SciPy. Run scripts from their own directories. Building the PDFs requires a standard pdfLaTeX installation with the packages named in their TeX preambles.

Stored test outputs record the successful checks performed during the research. Packaging does not imply that all earlier experiments were rerun at archive creation. Exact symbolic checks and numerical checks are distinguished in the review records.

## Source boundary

`SOURCES.md` lists the public research used. Selected source TeX and portfolio snapshots are included in `source-snapshots/` as reading context; their filenames do not assert an immutable upstream commit. They are distinct from manuscripts developed during this conversation. No upstream repository was modified or published.

Archive-local relative links and filenames may differ from scratch-workspace paths in historical documents. Original package SHA256SUMS files are omitted; the new top-level manifest covers the delivered bytes.
