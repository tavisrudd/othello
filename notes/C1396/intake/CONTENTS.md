# Contents and file map

Files in the numbered research folders are the preferred reading copies. All original deliverables are retained under `90_archive/` for auditability.

| Directory | Contents and purpose |
|---|---|
| `00_overview/` | Three-page master overview, PDF and LaTeX. |
| `01_noise_chooses_six_states/` | Packet V, final unchanged 12-page lead manuscript (`main.pdf`, `main.tex`); exact matrix/constant checks, numerical quadrature and optimization, reused six-mode certificates, figures and figure source, incremental literature audit, unsent Strogatz note. |
| `02_visual_proof/` | Final unchanged four-page visual companion and editable TikZ/LaTeX. |
| `03_exact_geometry/01_six_oscillators/` | Packet III, corrected edition of *The dodecahedral Kuramoto landscape*; proof of exhaustion via degree 252, critical orbit and graph certificates, arithmetic and Hermitian extensions, anisotropy experiment, vector figure and generator. |
| `03_exact_geometry/02_ten_oscillators/` | Packet IV, corrected edition of *When an energy landscape becomes a graph*; optical relaxation identity, order-ten ground-state graph, quartic and slowing law, Paley polygon spaces, excess intersection, rank/normal-cone certificates and figures. Includes research brief. |
| `04_foundations/` | Packet I, corrected edition of *Frustration, spectral rigidity, and global dynamics of conference networks*; general half-rank theorem, exact six-mode checks, rank-gap argument, Hermitian holonomy and anisotropy, signed/unsigned lift experiments, restricted SOS test. |
| `05_other_frontiers/` | Packet II, corrected edition of *Synchronization frontiers and structural rigidity*; seven further projects, analytic proofs, exact and numerical experiments, corrected priority discussion. |
| `06_audits/01_red_team_I-IV/` | Full unchanged adversarial audit, original claim ledger and input hashes, verbatim search queries/retrieval log, source and read-depth ledger, independent checker and fresh historic replay outputs. |
| `06_audits/02_noise_literature/` | Full unchanged incremental literature and risk audit of Packet V (queries and source read depths). |
| `07_reproducibility/` | Reproduction CLI, requirements, build/replay records from this consolidation, editorial diffs, instructions and environment. |
| `90_archive/original_deliveries/` | The five original ZIPs, all five original standalone research PDFs, both original visual files, original audit ZIP. Packet V's nested `prior/` files are preserved inside its original ZIP. The audit hash list refers to the original names here. |
| `90_archive/exploratory_work/` | Six additional working scripts recovered from the development directories, explicitly ungraded exploratory material. |

## Paper-level reading order

| Order | Paper | Edition / role |
|---|---|---|
| 1 | [Visual proof](02_visual_proof/noise_visual_proof.pdf) | Final visual introduction; exact sections versus schematic drawings distinguished. |
| 2 | [V: Noise chooses six states](01_noise_chooses_six_states/main.pdf) | Current lead paper; mass, capacity, optical resistance, first-passage theorem and conditional generalization. |
| 3 | [IV: When an energy landscape becomes a graph](03_exact_geometry/02_ten_oscillators/main.pdf) | Geometry and relaxation foundation; §§1–5 first; technical algebraic continuation §§6–8 separate. |
| 4 | [III: The dodecahedral Kuramoto landscape](03_exact_geometry/01_six_oscillators/main.pdf) | Exact six-mode degree and Morse classification; historical autumn section is not needed for any proof. |
| 5 | [I: Frustration, spectral rigidity, and global dynamics](04_foundations/main.pdf) | Earlier foundations, half-rank result, Hermitian branches, lifts; weaker real-plane bounds superseded by III. |
| 6 | [II: Synchronization frontiers and structural rigidity](05_other_frontiers/main.pdf) | Other research avenues and prior-work corrections, not part of the noise proof. |

## Literature and verification records

Read [the red-team audit](06_audits/01_red_team_I-IV/AUDIT.md) together with its [claim ledger](06_audits/01_red_team_I-IV/claim_ledger.tsv), [query log](06_audits/01_red_team_I-IV/search_log.txt), [read-depth ledger](06_audits/01_red_team_I-IV/sources.md), and [original input hashes](06_audits/01_red_team_I-IV/input_sha256.txt). The [incremental noise audit](06_audits/02_noise_literature/literature_audit.md) covers the later paper, including exact search strings, source passages and blockers. The first audit's line numbers correspond to `main.tex` inside the original ZIPs, not the corrected reading editions. The master claim ledger preserves those IDs and adds new entries for Packet V and the visual note.

### Original repositories

- Tavis Rudd, [conference-cut-spectra](https://github.com/tavisrudd/conference-cut-spectra), original motivation; not a bundled repository checkout.
- Tavis Rudd, [math-papers-summary](https://github.com/tavisrudd/math-papers-summary) and [ABSTRACTS.md](https://raw.githubusercontent.com/tavisrudd/math-papers-summary/refs/heads/main/ABSTRACTS.md), portfolio context; not a bundled repository checkout.
- [OpenAI Math](https://github.com/openai/math), [Anthropic formal-math](https://github.com/anthropics/formal-math), [Levent Alpöge](https://alpo.ge/): historical methodological leads, not mathematical dependencies. The historical audit does not establish validity of the autumn announcements. Full raw web responses and unavailable proof archives are not present.

For the exhaustive machine-readable file inventory and integrity data, use `SHA256SUMS` and `FILE_INDEX.tsv` at the root.
