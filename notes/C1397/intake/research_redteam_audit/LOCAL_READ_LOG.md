# Local packet reading and replay log

Audit date: 8 December 2026. Archive identities are pinned by `input_archives.sha256`. Local line numbers below refer to each archived `manuscript.tex`, not a new repository revision. Exact manuscript proof loci are listed for the substantive review; the files were also inspected in wider context. This is not a formal line-by-line proof check of all seven manuscripts. Some broad source excerpts were truncated in the interaction, so only the listed focused sections are credited. Every original archive manifest was checked before any replay, and every one checked again afterward.

| Packet | File | Focused text loci (line ranges in archived TeX) | Scope |
|---|---|---|---|
| 01 | selmer_research_packet/manuscript.tex | 88–158, 158–239, 242–290, 291–310 | finite Selmer descent, local conditions, common field, Kummer rank, selected cofinite application |
| 02 | kummer_research_packet/manuscript.tex | 100–205, 205–219, 252–319 | terminal parity, rational endpoints, finite-state coverage, irreducibility and quantitative degree claims; cumulative proof reviewed in context |
| 03 | tower_return_packet/manuscript.tex | 30–134, 133–195, 195–220 | source inputs, opposite path groups, two-sided independence and specialization/nonvanishing |
| 04 | optimal_selmer_fields_packet/manuscript.tex | 35–210 | coordinate optimum, stabilizers, capacity and minimization, exact vs lower-bound field-degree interpretations |
| 05 | period_one_packet/manuscript.tex | 27–123 | full mathematical body: return, local target, tensor identity, actual missing incidence sums, conditional consequence |
| 06 | exceptional_descent_packet/manuscript.tex | 25–170, 170–193, 203–end | complement/ramification, genus quotients and twists, determinant separation, resolvents, literature/assumptions |
| 07 | level3_descent_packet/manuscript.tex | 25–98, 97–163, 163–209, 209–281 | exact rank proof, saturation-free sieve, genus-two rank lower bounds, denominator and bounded-height sieve |
| 08 | cubic_cover_packet/manuscript.tex | complete new draft | proof written and checked during this turn; corrected dyadic interval before release |

Read each packet's README and dependency audit as supporting scope information; the archive digest fixes the exact version. For code, the audit re-executed the scripts listed in `replays/replay_status.json`; code inspection was targeted to the proof-critical arithmetic and boundary conditions. A successful replay is not a full code review or proof of correctness. Notably the original Fano repository's Sage/PARI certificates, original level-three permutation enumeration, discovery-only scripts, and full analytic-rank and height papers were not independently replayed. Source inspection of those repositories is separately logged in `SOURCE_LOG.tsv`.

`replay.py` is a reproducible orchestration of 20 core Python checks on copies of the archives. All exit codes were 0. Python 3.13.5 and SymPy 1.14.0. The independent C++ bounded enumerator from Packet 07 was also built with g++ 14.2.0 (`-O3 -std=c++17`) and executed against the archived finite-field filters; its output is byte-identical to `results/branch_cpp.txt` from the source archive. The filters are shared, so this independently checks the enumeration but not the derivation of the local conditions. Logs in `replays/` include pre/post integrity and outputs. Discovery replays omitted: Packet02 discover_primes.py; Packet07 rank_descent.py, sieve.py, refine.py. No original Sage/Magma/PARI computations attempted because those programs were unavailable.
