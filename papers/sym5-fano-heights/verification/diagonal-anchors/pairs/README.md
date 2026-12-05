# Eisenstein cusp-pair witnesses

Run `bash replay.sh --check` here, or use the parent replay. Python's
standard library suffices. Paths resolve from the bundle, so the working
directory used to invoke a script is immaterial.

`exponents.txt` is the labelled matrix printed in the manuscript's mixed
dyadic lemma. Delete its first, all-ones row, swap columns 4 and 5, and
retain all six columns. Indices are zero based after these operations.
The partner columns are `[4,3,1,0,2]`. Each row has precisely one partner
among columns 0 through 4 with the same exponent as column 5.

For each row pair choose its two partner columns. In the conjugate
matrix subtract column 5 and divide by `pi=1-zeta`, where
`zeta^2+zeta+1=0`. Check both that matrix and its conjugate, using the
same denominator `pi`. All twenty normalized minors have norm 1;
the corresponding undivided minors have norm 9. The checker represents
`a+b*zeta` by an integer pair `(a,b)`, verifies division by reconstruction
and checks each norm by conjugate multiplication and the determinant
of integer multiplication. Zero-first-row and repeated-column controls
have norm zero. The certificate covers precisely these twenty witnesses,
with no random input or geometric search.

`rank.py` independently reproduces the native F7 ranks and Gram identities:
rank five, full-row Hermitian Gram `6I`, first-five-column Gram `6I-J`,
and rank two for all twenty normalized blocks. The singular control has
rank one. Finite-field rank does not replace the exact integer norm check.

`bash replay.sh --native` is optional. Supply the two pinned artifacts
through `ERGODIS_RLIB` and `EVOLVE_RUNNER` as documented in the parent
README. Native Ergodis runs first, Evolve second, and exact integer replay
last. Evolve trains on ten original-matrix blocks and ten zero-first-row
controls, then passes the twenty corresponding conjugate holdout cases.
This finite sanity check does not prove the geometric identification
of the minors with the two star restrictions. That identification and
specialization are manuscript arguments.

Both portable and optional modes compare regenerated outputs byte for
byte and verify `SHA256SUMS` and `sizes.txt`. When the surrounding paper
sources are available, the parent input checker compares the copied
matrix with the printed one. The portable rank reduction is independent
of Ergodis; the integer-pair checker is the exact-norm trust boundary.
