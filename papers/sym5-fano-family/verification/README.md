# Finite verification

Run from the standalone paper root:

```sh
bash verification/replay.sh --check
```

The check uses Python 3, GNU coreutils, PARI/GP and Singular. The paper's manuscript development shell supplies these tools. It has no external Git checkout dependency. All sources and certificates needed by the portable replay are included.

- family-graphs: both graph rows at u=3/2, their geometric charts and elliptic transports, with full optional line-domain and marked-sum replays.
- family-transfer: exact rational specialization and good-prime torsion determinants at u=3/2 and u=78/25.
- progression-inputs: finite local models, seed row rank and the eight-point good-model checksum at seven; archived native/Evolve controls with independent Fraction replay.
- cm-exclusion: exact rational check that no fibre of the progression and not u=3/2 has complex multiplication (`lem:no-cm`): the j-invariant of the model agrees with the closed form, j(7) differs from each of the thirteen rational complex multiplication j-invariants modulo 5, 23 or 97, and j(3/2) is not an integer. Standard-library Python with exact fractions; it runs in under a second.
- fricke-hauptmodul: exact check of the identities in `rem:fricke`: the q-expansions of j(tau) and j(3tau) against the eta-quotient Hauptmodul of Gamma_0(3), with the cusp-order bound that makes finitely many coefficients decisive; the exchange of the two j closed forms under z -> 729/z; and (5z-729)/(z-5) = u^2 with the twisting factor equal to (3u/z)^2. Standard-library Python with exact integers and fractions (Ergodis has no power-series layer); it runs in under a second.
- zline-twist: exact rational-function check for `sec:zline`: the reciprocal root curve R_w is the quadratic twist of E_z by delta(z) = (5z-729)/(z-5), with coefficients a(k^2 delta)^2 and b(k^2 delta)^3 for k = 3/z; on the parameter line delta = u^2 and the transport scale is c = ku; the seed z(7) = -11 has delta = 49; sample seven-adic valuations show that every reduction type at seven occurs on the z-line (`lem:local-seven`). Standard-library Python with exact fractions; it runs in under a second.
- root-numbers: the sign of the functional equation of L(Sym^5 E_u, s) for every u = ±a/b with max(a,b) <= 4000 (PARI/GP `lfunsympow`, imported), the explicit formula of `prop:root-number` checked against it on every fibre, a sympow cross-check up to height 40, and `symbolic.gp` with the polynomial identities used in the proof of the factors at p >= 5, p != 11. The release check runs `symbolic.gp` and recomputes heights up to 100 against `summary.json` (seconds). The full census, `bash verification/replay.sh --root-numbers-full`, needs Watkins' sympow and took about 19 minutes with 10 workers; its schema string was renamed when the bundle was packaged, with the data unchanged.
- fibre-9-5: the fibre u = 9/5 (`prop:third-fibre`). `graphs/` follows family-graphs: geometry certificate at 149, 401 and 419 (smooth marked cubics, conic covers and root curves, nonempty charts), retained marked sums for eight markings, transports and the assembled rows (`rows.json`: graph values (0,5) at 149 and A = 1 at 419, determinant 2 modulo seven). `invariants.gp` computes det(1 - F_l | M) modulo seven at good primes, with controls at u = 3/2 and 176c2. `lvalue/` holds the PARI local data of L(Sym^5 E, s) (`local.gp`, `sym5.local`), the interval-arithmetic certificate and outputs for L, L', L'' at s = 3 (`sym5.cert`, `value.json`, `check.json`) and the sympow Taylor coefficients (`sympow.txt`). The release check replays the graph check, the invariants and the local data. `--sympow` needs sympow; `--lvalue` needs the Ergodis tools binary in `ERGODIS_BIN`, which is not distributed with this paper, so the L-value enclosure is replayable only with that kernel. Line-domain and marking regeneration follow `fibre-9-5/graphs/replay.sh` (minutes to a quarter of an hour per marking, SageMath).
- seed-inputs: arithmetic on the imported seed determinant and progression modulus. The specialization and density arguments remain mathematical arguments in the manuscript; this script proves neither.

The optional `bash verification/replay.sh --graphs-full` requires SageMath with NumPy and a C17 compiler and reruns line enumeration. It is separate from the fast release check.

SHA256SUMS and byte-counts.tsv cover the durable files, excluding inventory files and hidden replay scratch. Child manifests retain their own integrity checks.
