# Arithmetic certificates

From the manuscript root, run

```sh
nix develop path:./verification/arithmetic -c bash verification/arithmetic/replay.sh
```

The lock file pins Python 3.14.6 and PARI/GP 2.17.3 on x86-64 Linux.
The replay checks `SHA256SUMS` and compares fresh output against the
four bundled certificates. It is deterministic and needs no data outside
this directory, apart from the pinned tools. The computation takes
seconds and uses small integer matrices.

| Script and retained output | Exact scope |
| --- | --- |
| `saturation.py`, `twist.gp` and `saturation.txt` | The three-division abscissae, the label invariants and all 252 exterior generators at three. At five, the dimension of the fixed tensors' symmetric image, the Frobenius normalization at 23, the local Tate pure coordinate, and the elliptic twist's conductor, local component orders and rank bounds. |
| `tate-minors.py` and `tate-minors.txt` | Exact maximal-minor gcds on the inertia torsion quotient at 11, with two Frobenius lifts and with the dual lattice as a control. |
| `torsion.py` and `torsion.json` | Frobenius determinants at 3 and 19 and the fixed vectors among all `4^6` vectors of each mod-four lattice under the full group of 96 invertible matrices. The manuscript gives a local argument for the requisite order-three element and `-1` modulo four. |
| `dyadic.py` and `dyadic.txt` | The dyadic quotient matrix, the three invariant halves and their projected boundaries at 11, the cubic unit calculation, the degree-six good model and the leading-term scalar simplification. |

The finite graph eligibility output covers the split good elliptic
target primes from 13 through 269 with distinct residual elliptic
eigenvalues `1` and `q mod p` and with `v_p(#E(F_q)) = 1`. The
point at 257 checks the elliptic coordinate alone. The evaluation of
either Fano class in that coordinate and the absolute integral dyadic
exponential volume are outside the computations.

The default linear-algebra replay uses exact integer arithmetic and
prime-field elimination. It was also checked with Ergodis for the
modular ranks, including the mod-four count by successive binary
ranks. To repeat that cross-check, set `ERGODIS_SOURCE` to a checkout
of the public Ergodis sources and `ERGODIS_RLIB` to the absolute
path of a compatible compiled library from that toolchain, then run

```sh
nix develop path:./verification/arithmetic -c \
  nix develop "path:$ERGODIS_SOURCE/nix" -c bash verification/arithmetic/replay.sh
```

The rank driver is `rank.rs`. The Tate minor check is independent of
that driver. The twist data uses PARI's elliptic algorithms and
checks the local components, rank bounds, and the order-five point
by exact arithmetic. The Selmer bound uses the cited published
five-primary BSD result. The scripts check the finite calculations in
the proof, while the geometric realization, cohomological descent
and comparison theorems are established or cited in the manuscript.
