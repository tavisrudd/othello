# Consolidation and correction history

## Release 2026-12-08

The consolidated edition has six preferred PDF/TeX reading copies (five research papers and one visual proof) plus a new overview. No proof was rewritten to claim a new theorem in this release; the changes are targeted editorial attribution and status corrections. All original mathematical artifacts and historical logs remain available in immutable form.

| Packet | Changes to reading edition | Original provenance |
|---|---|---|
| I | Explicit BVB Theorem 3.4 attribution, classical correlation-matrix reference, exact planar result and dodecahedral graph now marked resolved in III, old proof strategies labelled historical, Hermitian matrix-family and lift-replay cautions. Original weaker bound/proof retained as a developmental argument. | `conference_networks_packet.zip` and standalone PDF |
| II | Direct attribution of Gumbel distribution to Sinha–Ghosh; exact theorem overlap unresolved. Rational-cluster transfer labelled prior specialization of O'Keeffe. Added Paley ETF prior work, winding framework note, updated priorities and minor copy edit. | `synchronization_frontiers_packet.zip` and standalone PDF |
| III | Added post-audit evidence note and prior algebraic Kuramoto citation; marked autumn leads historical and nonessential; updated publication role. Degree and dynamics proofs preserved. | `dodecahedral_kuramoto_packet.zip` and standalone PDF |
| IV | Added post-audit scope note and Halmos/two-projection citations; updated noise status after V; exact geometry and excess calculations retained. | `energy_landscape_graph_packet.zip` and standalone PDF |
| V | Main PDF, TeX, all certificates and figures unchanged. README redirected to consolidated sibling folders. Original nested `prior/` subdirectory is still present inside preserved original V ZIP rather than duplicated in the preferred reading copy. | `noise_chooses_six_states_packet.zip` and standalone PDF |
| Visual | Final PDF and matching TikZ/TeX unchanged; companion README added. | Original visual files |

The exact TeX diffs for I–IV are in `07_reproducibility/editorial_patches/`; the source line numbers in the historical claim ledger refer to the unmodified TeX within the original ZIPs. The four corrected manuscripts were recompiled with pdfLaTeX. Build output is in `07_reproducibility/build_logs/`. No historical execution output was overwritten or recharacterized.

## Provenance details

The original red-team audit's eight SHA-256 input checks pass against the copies under `90_archive/original_deliveries/`. Packet III's originally delivered standalone PDF and ZIP-internal `main.pdf` have different bytes but matching text and page count; both are retained, not silently conflated. The original audit covered both files. The corrected edition is built from the exact original ZIP-internal TeX. The original V PDF and ZIP's internal PDF are identical. All later visual-proof artifacts refer to the final delivered versions, not intermediate renders.

Six additional working Python scripts were recovered and archived separately. Transient LaTeX auxiliaries, intermediate render PNGs and bytecode caches are not research inputs and are excluded. The historic search and retrieval records are unchanged. No external full text, missing raw search response, historical unrecorded query or Lean project was fabricated. No new literature search was performed for this packaging task.
