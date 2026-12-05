# Diagonal finite heights at two and three

At the fibre $u=3/2$, both diagonal heights vanish at two. At three their finite contributions are $46656\log 3$ for the direct cycle and $384\log 3$ for the reciprocal cycle. The [report](report.org) gives the proof in the family frames and the separate bounds for ordinary rational target functions.

Run from the Othello checkout with the accepted heights revision and the sibling height-routing bundle available.

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1349/diagonal-small-primes/replay.sh --native
bash notes/C1349/diagonal-small-primes/replay.sh --check
```

The native replay checks the artifact pins, compiles a short adapter with Rust 1.95.0, runs native Ergodis, and runs Evolve on its output. Both modes end by recomputing the rational arithmetic from the inputs. Each regenerated transcript is compared byte for byte. The replay caps virtual memory at 4 GiB, compilation at 120 seconds and Evolve at 30 seconds.

- [inputs.json](inputs.json) records the curve, residue exponent, height and isogeny degrees, and chart formulas. [input-SHA256SUMS](input-SHA256SUMS) pins the accepted parameter valuations and the compiler and artifact validator in the sibling height-routing bundle. [snapshot-SHA256SUMS](snapshot-SHA256SUMS) pins the mathematical sources at Othello revision `36fd39db5`.
- [native.txt](native.txt) records the exact integer orders and coefficients, the valuations used in the two good models and the ternary abscissa control, and the normalization checks. The native adapter tests the reciprocal norm equation over the Ergodis field of order 17 for parameters of valuation zero through seven, with candidate divisors one and 243. It also checks the endpoint restrictions and the ternary midpoint.
- [evolve.json](evolve.json) records the Evolve check on these 16 ternary cases. The training and holdout sets each contain eight cases on disjoint parameter valuations. Acceptance requires both the domain flag and the norm-equation flag. This is a finite control on applying the imported rule.
- [check.txt](check.txt) records the independent exact rational replay. Python's standard-library Fraction evaluates the integer divisions and checks the native transcript over the rationals because the finite-field test and the Evolve predicate alone do not verify the magnitudes of the orders. The geometric applicability and the descent proof are in the report.

The default Ergodis library and Evolve binary are the existing debug artifacts in the Ergodis private target. For relocated byte-identical copies, set `ERGODIS_RLIB` and `EVOLVE_RUNNER`. The [validator](../height-routing/native-env.sh) checks the Rust release and compiler commit and both artifact hashes. The [manifest](SHA256SUMS) covers the report and all replay files except the manifest itself. [sizes.txt](sizes.txt) gives their byte counts. All replay scratch is removed on exit.
