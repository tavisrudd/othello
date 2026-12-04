# Two determinant tests modulo 49

Enter the pinned shell with `nix develop ~/src/ergodis/nix` before running the commands below. Its Rust compiler matches the cached Ergodis library. A rustup compiler with the same version number can reject that library with E0514.

The ordinary interpolation multiplier is \(18\bmod49\). The local Kummer certificate fixes the indicated minor at \(1\bmod7\). Its compatible lifts, before imposing any additional cohomological conditions, take all seven residues \(1+7j\bmod49\). The eight-line Kummer presentation of Paper B has an independent obstruction to supplying the missing digit by direct lifting.

Let \(R=\mathbf Z/49\). Evaluate quintics at \((1,0)\) modulo seven. For *any* \(R\)-linear lift \(L\) of that functional, write \(u=L(X^5)\), \(v=L(X^4Y)\). Then \(u=1\bmod7\) and \(v=0\bmod7\). Acting on forms by \(Y\mapsto Y+7tX\) changes these evaluations to \(u,v+7tu\). The two rows have minor \(7tu^2=7t\bmod49\). For \(t\ne0\bmod7\) they cannot be multiples of one another. The other four coefficients of \(L\) do not enter this invariant two-dimensional subspace. Split Tate inertia at eleven supplies such an element: its parameter has valuation three, a unit at seven. Choose the marked line transverse to the transvection axis; on functions the inverse or a change of generator changes \(t\) by a unit. The determinant twist acts trivially on the transvection. This element fixes all eight residual lines, so on any lift of the *same* induced line-character model it must preserve each character line. The tested equivariance is necessary even if one permits a new scalar character at level 49.

For the local Euler test, use \(\alpha^2+2\alpha+7=0,\ \alpha=5\bmod7\). Pairing the six factors in the Stage 2 report reduces the multiplier modulo 49 to \(((1-7\alpha^{-3})(1-\alpha^{-1}))^2\). Native Ergodis joins the finite-ring operations, selects the unique root 26 with inverse 17, and returns the two factors 8 and 33. A separate join enumerates the possible determinants of lifts of the two actual witness rows \((3,1),(6,0)\). These are projections of the given residual plane; the computation selects no preferred lift of the Fano cycles.

## Replay

Run from this directory. Python 3 serializes the relevant ring-operation tables, dispatches the workers and checks their output. Native Ergodis verifies the resulting relations and emits all 343 restricted transvection minors. Evolve trains on 245 native outputs, holding out two of the seven possible second-coordinate lift digits (98 rows); it selects the single predicate \(t=0\). The algebra above proves its exact domain.


```sh
set -o pipefail
sha256sum -c SHA256SUMS
python3 probe.py | cmp - certificate.json
```

Set `ERGODIS_TOOLS` and `ERGODIS_EVOLVE` to the native `ergodis-tools` and `hadamard` binaries if they are outside the default cache location. The tested binary SHA-256 digests are `faaedc1ec28c12b2bd6af12e9300a1e2cb6d2dfc2b985e5c51e1ddcbb18240cb` and `b7019947af92d87bdff694cc9e16f09498d9fe10334108b7b66a75dcf311bf19`. The certificate refers to [the local Kummer output](../local-log-probe/certificate.txt) for the two witness rows. All reported mod-49 quantities here are finite identities. None is the global Bockstein determinant.
