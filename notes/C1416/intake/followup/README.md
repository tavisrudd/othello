# Sym7 follow-up: real-place obstruction and twist redesign

Start with `FOLLOWUP.pdf` (8 pages) or its source `FOLLOWUP.md`, then `CLAIMS.md`. The preceding audited research packet is included byte-for-byte as `../prior_audited_packet.zip`. It includes the original 15-page memorandum and the 11-page audit addendum, with their scripts and literature review.

## Reproduce the new certificates

Requirements: C++17 compiler with `__int128` support (GCC or Clang), Python 3 and SymPy. Use assertions-enabled builds (do not pass `-DNDEBUG`). From this directory:

```sh
./replay.sh
```

The C++ programs perform exact point counts using finite-field group operations and the Hasse interval; ambiguous counts fall back to direct counting. The atkin-lehner program also computes the correspondence traces at 11. The Python scripts check the isogeny coefficient identities, Newton and reciprocity reconstruction, all possible cyclotomic factors, the fifth-trace holdout, and the branch congruences. The replay script compares the regenerated CSVs and JSONs with the supplied certificates. It writes all intermediates to a temporary directory. The numerical verification is distinct from the theoretical arguments in the memorandum.

## Contents

- `atkin_lehner.cpp`, `traces11.csv`, `verify_tate.py`, `results11.json`: full rank-14 Frobenius polynomial at 11, including a fifth-trace holdout.
- `collision5.cpp`, `traces5.csv`: exact point counts of the main limiting twist-by-t family at 5, for weights 1,3,5,7.
- `redesign5.cpp`, `redesign_traces5.csv`: good-prime counts for the new branch mod 5.
- `verify_followup.py`, `results_followup.json`: exact polynomial reconstruction and Hodge/branch calculations.
- `CLAIMS.md`: separates derived proof candidates, replayable calculations, imported hypotheses and open steps.

Optional PDF regeneration: `pandoc FOLLOWUP.md --pdf-engine=pdflatex -o FOLLOWUP.pdf`.
