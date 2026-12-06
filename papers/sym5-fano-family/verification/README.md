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
- seed-inputs: arithmetic on the imported seed determinant and progression modulus. The specialization and density arguments remain mathematical arguments in the manuscript; this script proves neither.

The optional `bash verification/replay.sh --graphs-full` requires SageMath with NumPy and a C17 compiler and reruns line enumeration. It is separate from the fast release check.

SHA256SUMS and byte-counts.tsv cover the durable files, excluding inventory files and hidden replay scratch. Child manifests retain their own integrity checks.
