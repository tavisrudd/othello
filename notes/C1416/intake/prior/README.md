# Sym7 research packet — red-team, literature audit and extensions

Start with **audit/ADDENDUM.pdf** (or its editable Markdown source). The original packet is preserved in `original/`. The new addendum is authoritative where it qualifies old claims. `audit/LEDGER.md` summarizes status, `audit/LITERATURE.md` records the literature audit.

## Reproduce

```sh
cd original
sha256sum -c SHA256SUMS
python3 verify.py > /tmp/sym7_original_replay.json
cmp results.json /tmp/sym7_original_replay.json
cd ../audit
g++ -O3 -std=c++17 parabolic.cpp -o /tmp/sym7_parabolic
/tmp/sym7_parabolic > /tmp/sym7_parabolic_replay.csv
cmp parabolic_traces.csv /tmp/sym7_parabolic_replay.csv
python3 verify_upgrades.py > /tmp/sym7_upgrade_replay.json
cmp upgrade_results.json /tmp/sym7_upgrade_replay.json
# Optional symbolic factorization and exhaustive cyclotomic factor test (SymPy):
python3 verify_symbolic.py > /tmp/sym7_symbolic_replay.json
cmp symbolic_results.json /tmp/sym7_symbolic_replay.json
```

The C++ program uses exact arithmetic, the standard Hasse bound and deterministic point-order tests; about 25 seconds on the development container. It needs a GCC/Clang-compatible `__int128`. `verify_upgrades.py` is standard-library only; `verify_symbolic.py` requires SymPy. `parabolic_traces.csv` contains columns d, q, number of good parameters, good parameter Frobenius orbits, direct-count fallbacks, and trace. Polynomial coefficients in JSON are in descending order.

The packet contains numerical certificates and mathematical derivations, not peer-reviewed proofs. **No characteristic-zero primitive Sym7 seed or compatible family has been constructed.** In particular the p=7 calculation bounds global Tate directions but does not show that one exists. All-depth and optimal-field consequences remain conditional. The literature audit is targeted, not exhaustive. See the ledger for details.
