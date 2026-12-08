# Reproducibility and integrity

## 1. Verify the frozen distribution

After extracting the consolidated ZIP, enter the directory containing this file and run:

```sh
python3 verify_bundle.py
```

This is read-only, uses only the Python standard library and checks the complete dossier manifest, all nine component manifests, all historical archive members and the seven exact input hashes in the literature audit. The SHA256SUMS files use paths relative to their own directories. Alternatively, on a system with GNU coreutils, `sha256sum -c SHA256SUMS` checks the top-level manifest.

The original audited archives are byte-for-byte preserved in `provenance/original_archives/`. In particular, the historical audit's line references and hashes must be checked against these originals, not a later corrected manuscript. The only modified component is Packet 06 (its LaTeX, PDF, README, AUDIT and manifest). The original script and certificate bytes are unchanged.

## 2. Replay without changing archival evidence

Many scripts regenerate JSON, CSV or log outputs. Work on a separate copy of the entire extracted dossier or a copy of the relevant component. A replay is not itself a proof of the geometric input hypotheses.

The historical audit replay environment was Python 3.13.5, SymPy 1.14.0, and g++ 14.2.0. Some packet checks also require NumPy. See each packet README for exact dependencies, script order and optional discovery steps. TeX Live with the document's packages is needed for PDF builds. No Sage, PARI, Magma or Lean workflow is implied by the included Python code.

From a disposable copy of the dossier root:

```sh
python3 research_redteam_audit/replay.py "$(pwd)/packets"
python3 research_redteam_audit/redteam_checks.py
```

This repeats the 20 historically audited core checks of Packets 01–07, with the same unchanged scripts in the active components. It writes new logs in the *copy's* audit directory. For an exact historical replay (including Packet 06's previous wording), extract the seven historical inputs from `provenance/original_archives/` into a separate parent directory and supply that parent to `replay.py`. Use the archive names preserved in the original audit README. No new 20-script replay is asserted for the consolidation itself; the earlier successful logs are included intact.

Packet 08 was developed and checked separately in the previous investigation. In a disposable copy of its directory:

```sh
python3 rank_bounds.py
python3 dyadic.py
python3 cover_descent.py
```

Run the independent C++ enumeration using the full Packet 07 README instructions. Its Python and C++ enumerations use shared finite-field filter tables, so the comparison checks the enumeration independently but not the derivation of those tables.

## 3. Script inventory

The following are the active computational programs; the output files and historical replays are kept in their original locations. The file-level TSV also records all scripts and certificates. Use the original per-packet README rather than executing the inventory as a blind command list.

| Packet | Programs |
|---|---|
| 01 | `verify.py`, `kummer_witness.py`, `verify_depth3.py` |
| 02 | `verify_symbolic.py`, `certify_walks.py`, `verify_norms.py`, `rank_bounds.py`, `discover_primes.py` |
| 03 | `verify_returns.py`, `verify_geometry.py` |
| 04 | `verify_optimal.py` |
| 05 | `verify_geometry.py`, `verify_local.py`, `verify_tensor.py`, `verify_raw.py` |
| 06 | `verify_descent.py`, `verify_parity.py` |
| 07 | `rank_descent.py`, `sieve.py`, `refine.py`, `verify_twists.py`, `rank_obstructions.py`, `verify_mw.py`, `branch_sieve.py`, `verify_branch.cpp`, `compare_branch.py` |
| 08 | `rank_bounds.py`, `dyadic.py`, `cover_descent.py` |
| Audit | `replay.py`, `redteam_checks.py` |

The original audit replay intentionally omitted some exploratory/discovery scripts; see `research_redteam_audit/LOCAL_READ_LOG.md` and `replays/replay_status.json`. All distributed scripts, including those not replayed in the audit, are retained.

## 4. Manuscript builds

Each packet directory contains a self-contained LaTeX manuscript source and a prebuilt PDF. In a disposable copy, run the local README's TeX build instructions (usually `pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex` twice; rerun if references request it). Only the amended Packet 06 PDF was rebuilt in the consolidation. Its final compile log is saved under `provenance/corrections/`.

## 5. Interpret the certificates narrowly

A checksum proves preservation of bytes, and successful program execution proves the recorded computation ran; neither substitutes for a proof of the hypotheses. A finite-state certificate can imply an all-depth result if the transition and coverage proof holds. A finite height enumeration cannot imply global rational-point completeness without a separately proved height bound. No original weighted Fano detector has been independently replayed, and no complete original source-repository snapshot or newly announced proof archive is included. Source locators and read-depth records remain in the literature audit.
