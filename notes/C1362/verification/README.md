# C1362 finite checks

`divided_pushforward.py` performs the finite F_2 and integer linear algebra behind
Lemmas 1-3 of `../report.org`: the A5 commutant on H_2, the five A5-stable halves of
H_2 (x) R[2], the content and mod-2 image of the label-determinant map Phi on the
exterior fifth power of each half's preimage lattice M, and the splitting
Sym^5 R[2] = N_1 (+) T'/2T. It writes `certificate.json` and exits nonzero on any
failed assertion.

F_2 ranks and null spaces run through native Ergodis (`rank_native.rs`,
`ergodis::matrix::Matrix::{canonical_row_basis, null_space}` over GF(2)), and each
result is cross-checked against a pure-Python eliminator. The integer parts (lattice
basis by Hermite reduction, index by exact determinant, the 120-term
determinant of linear forms, gcd content) are exact Python integers, because the
native interface works over finite fields only.

Replay from this directory (native, then the independent portable run):

```sh
ERGODIS_RLIB=/home/tavis/src/ergodis-public/target/debug/deps/libergodis-8a16761e96c7e1a4.rlib \
  bash replay.sh
bash replay.sh --portable
```

The native run used rustc 1.95.0 (selected in `replay.sh` as `rustc +1.95.0`) (commit 59807616e1fa2540724bfbac14d7976d7e4a3860)
and the Ergodis rlib with SHA-256
30738ebd4fac11882260fd2adb1c5728b3b1e904a49ea73e2ac1a43f78f280b0
(ergodis-public checkout f8b82de; the rlib at the five-index pin was not available
for this compiler). Each run takes under one second and well under 4 GiB.
`certificate.json` as committed is the native run's output; the portable run
writes an identical file except for `f2_backend`.
