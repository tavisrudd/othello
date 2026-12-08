# Primitive symmetric-power cycles — consolidated research dossier

**8 December 2026 · Research drafts for Tavis Rudd · Packets 01–08 and cross-packet audit**

This is the canonical consolidated distribution of the eight generated research packets. It includes the current manuscripts (PDF and editable LaTeX), every script and certificate in their source archives, execution logs, dependency audits, and the literature/read-depth audit. The original archive bytes are preserved separately for provenance, not as additional active versions.

## Start here

| File | Purpose |
|---|---|
| [CONTENTS.md](CONTENTS.md) | Numbered manuscript index and directory guide |
| [DISPOSITION.md](DISPOSITION.md) | Overall results, evidence levels, dependency map, open problems and research priorities |
| [CORRECTIONS.md](CORRECTIONS.md) | Incorporated correction, earlier fixed bug and historical limitations |
| [REPRODUCE.md](REPRODUCE.md) | Integrity checks, script inventory and safe replay instructions |
| [research_redteam_audit/REDTEAM.md](research_redteam_audit/REDTEAM.md) | Full adversarial review and literature comparison |
| [research_redteam_audit/SOURCE_LOG.tsv](research_redteam_audit/SOURCE_LOG.tsv) | Source locators, versions, exact read loci and evidence depth |
| [FILE_INVENTORY.tsv](FILE_INVENTORY.tsv) | File-level inventory of the active packets and audit |

## Overall objective and status

The immediate objective is infinite-dimensionality of the primitive symmetric-fifth summand of the rational Griffiths group of the fifth self-product of every non-CM elliptic curve over Q. The longer-term target is the analogous assertion for every odd symmetric power and all non-CM algebraic elliptic curves.

The dossier develops two complementary strands: explicit tower representations and their Selmer consequences (01–05), and arithmetic reductions for removing exceptional specializations (06–08). The standalone signed-permutation field optimization (04) is the cleanest independent theorem. The arithmetic tower and descent computations provide reusable, exact certificates; their applications to actual cycles retain the relevant original geometric or modular-cover hypotheses. The original geometric detector is the highest-impact unresolved verification dependency. Neither the universal symmetric-fifth result nor the full odd hierarchy is established by this dossier.

## Version policy

Use the expanded folders in `packets/` for current mathematical work. Packet 06 has been corrected in both its TeX and PDF at Lemma 5.1, following audit finding R4. Packet 08 is the released, corrected dyadic version. All other active files are byte-identical to the original archived packet files. The historical audit itself is preserved verbatim, so its line references refer to the historical inputs in `provenance/original_archives/` rather than any later edits. Earlier bounded results are retained as history; use the stronger later results with their stated scope.

## Integrity

From the extracted dossier root, run `python3 verify_bundle.py`. It checks the top-level SHA-256 manifest, all nine active component manifests, original archive identities and their internal manifests, and the seven archive hashes in the historical audit. It does not rerun mathematical computations. See `REPRODUCE.md` for the earlier replay evidence and instructions to rerun on a separate copy.

This is a research handoff, not a referee report, priority determination, proof-assistant certification or a complete copy of the underlying public source repositories. The literature logs are preserved as recorded; no new literature search or complete proof audit was performed for consolidation.
