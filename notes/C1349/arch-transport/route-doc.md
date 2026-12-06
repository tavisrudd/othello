# Parameter paths and reciprocal normalization

The two mixed paths in the u-plane and the four diagonal paths in the s-plane stay more than 1/100 from their listed poles. The certificate isolates the real poles in intervals with denominator one million and computes a lower bound for each segment's squared distance to those intervals. Zero is regular in the infinity chart, whose denominator there is 160. Each numerical step checks its own Taylor disc as well. [Exact route data](route.json) · [Rational checker](route-check.py)

The native calculation checks the contour geometry and the nonzero tangent rows modulo 29 using Ergodis. Ergodis-Evolve tests the finite crossing predicate on held-out cases. The independent rational check applies the chain rule at the endpoints, verifies the cleared polynomial identity for the diagonal connection coefficient and checks the degree-three period matrix on the symmetric-fifth cup. The matrix scales the cup by 243. Dividing both vectors by 243 gives the reciprocal diagonal factor 1/243. [Native calculation](route-native.rs) · [Holdout](route-evolve.json)

The Green solver uses complex elliptic periods, power-series division, analytic tail bounds and validated Hodge solves. The native ball setup and finite-predicate Evolve runner cover the earlier scalar and route checks. The pinned heights-note modules supply the analytic routines. The interpreter used for the complex transport was Python 3.12.12 with python-flint 0.9.0 and FLINT 3.6.0. The interpreter and package identifiers and the mathematical source hashes are recorded separately. [Interpreter record](route-interpreter.json) · [Pinned sources](route-pins.json)

To replay the finite path checks from the Othello root, run either command.

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1349/arch-transport/route-replay.sh --native
bash notes/C1349/arch-transport/route-replay.sh --check
```
