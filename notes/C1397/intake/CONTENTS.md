# Contents and directory guide

The directory names below retain their original archive names so the original reproduction tools continue to work. Every numbered packet has a manuscript PDF and TeX source, a README, an AUDIT, executable checks, recorded results and its own SHA256SUMS. All paths are relative to the dossier root.

## Numbered manuscripts (active copies)

| No. | Subject | PDF | Editable source | Evidence and reproduction |
|---:|---|---|---|---|
| 01 | Selmer rank amplification and simultaneous twists | [PDF](packets/selmer_research_packet/manuscript.pdf) | [TeX](packets/selmer_research_packet/manuscript.tex) | [README](packets/selmer_research_packet/README.md) · [Audit](packets/selmer_research_packet/AUDIT.md) · [Results](packets/selmer_research_packet/results/) |
| 02 | All-depth forward Kummer independence | [PDF](packets/kummer_research_packet/manuscript.pdf) | [TeX](packets/kummer_research_packet/manuscript.tex) | [README](packets/kummer_research_packet/README.md) · [Audit](packets/kummer_research_packet/AUDIT.md) · [Results](packets/kummer_research_packet/results/) |
| 03 | Multiple return detectors and reverse tower | [PDF](packets/tower_return_packet/manuscript.pdf) | [TeX](packets/tower_return_packet/manuscript.tex) | [README](packets/tower_return_packet/README.md) · [Audit](packets/tower_return_packet/AUDIT.md) · [Results](packets/tower_return_packet/results/) |
| 04 | Optimal fields for signed-permutation representations | [PDF](packets/optimal_selmer_fields_packet/manuscript.pdf) | [TeX](packets/optimal_selmer_fields_packet/manuscript.tex) | [README](packets/optimal_selmer_fields_packet/README.md) · [Audit](packets/optimal_selmer_fields_packet/AUDIT.md) · [Results](packets/optimal_selmer_fields_packet/results/) |
| 05 | Period-one Fano detector at 43 | [PDF](packets/period_one_packet/manuscript.pdf) | [TeX](packets/period_one_packet/manuscript.tex) | [README](packets/period_one_packet/README.md) · [Audit](packets/period_one_packet/AUDIT.md) · [Results](packets/period_one_packet/results/) |
| 06 | Exceptional-set descent **(corrected)** | [PDF](packets/exceptional_descent_packet/manuscript.pdf) | [TeX](packets/exceptional_descent_packet/manuscript.tex) | [README](packets/exceptional_descent_packet/README.md) · [Audit](packets/exceptional_descent_packet/AUDIT.md) · [Results](packets/exceptional_descent_packet/results/) |
| 07 | Rank-one descent, twist elimination and H1 sieve | [PDF](packets/level3_descent_packet/manuscript.pdf) | [TeX](packets/level3_descent_packet/manuscript.tex) | [README](packets/level3_descent_packet/README.md) · [Audit](packets/level3_descent_packet/AUDIT.md) · [Results](packets/level3_descent_packet/results/) |
| 08 | Cubic-field elliptic covers **(corrected release)** | [PDF](packets/cubic_cover_packet/manuscript.pdf) | [TeX](packets/cubic_cover_packet/manuscript.tex) | [README](packets/cubic_cover_packet/README.md) · [Audit](packets/cubic_cover_packet/AUDIT.md) · [Results](packets/cubic_cover_packet/results/) |

## Red-team and literature audit

All files in `research_redteam_audit/` are the unmodified historical audit distribution.

| Artifact | Content |
|---|---|
| [redteam.pdf](research_redteam_audit/redteam.pdf) | Readable audit report |
| [REDTEAM.md](research_redteam_audit/REDTEAM.md) | Full editable report, R1–R6, disposition, literature comparison |
| [SEARCH_LOG.md](research_redteam_audit/SEARCH_LOG.md) | Exact recorded search queries, navigation and retrieval failures |
| [SOURCE_LOG.tsv](research_redteam_audit/SOURCE_LOG.tsv) | Source-specific inspected sections/pages and evidence depths |
| [LOCAL_READ_LOG.md](research_redteam_audit/LOCAL_READ_LOG.md) | Local manuscript proof loci, archive versions and computation scope |
| [input_archives.sha256](research_redteam_audit/input_archives.sha256) | Seven historical input archive digests |
| [replay.py](research_redteam_audit/replay.py) | Original orchestration of 20 core Python replays |
| [redteam_checks.py](research_redteam_audit/redteam_checks.py) | Determinant-coset and cyclic-subgroup checks |
| [replays/replay_status.json](research_redteam_audit/replays/replay_status.json) | Recorded per-script results and runtimes |
| [replays/](research_redteam_audit/replays/) | Complete distributed replay logs and C++ comparison |

## Provenance and corrections

- `provenance/original_archives/` — nine exact original ZIP files: eight packets and the audit. These are frozen evidence, not current working copies; Packet 06's original has the known wording issue.
- `provenance/corrections/packet06_manuscript.diff` — exact TeX patch.
- `provenance/corrections/` — corrected manuscript build records and notes.
- `provenance/original_integrity.log` — original component checksum checks from this consolidation.
- `SHA256SUMS` — complete dossier manifest (except itself).
- `verify_bundle.py` — standard-library, read-only integrity verifier.
- `FILE_INVENTORY.tsv` — file-by-file active contents and checksum; historical ZIP files listed separately in the global manifest.
