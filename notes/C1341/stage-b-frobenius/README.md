# Frobenius rank replay

From the Othello root use the Nix compiler matching the Ergodis library.

    nix develop ~/src/ergodis/nix -c bash notes/C1341/stage-b-frobenius/replay.sh

Set ERGODIS_RLIB to override the existing core artifact. The count uses native
Ergodis SmallField at the two field sizes supported by that interface. It
cross-checks those sums against polynomial-basis arithmetic and uses that
arithmetic for larger sizes. The full multiplicative orbit in each polynomial
quotient certifies the field used. The three columns in raw-counts.txt are
the extension degree, the low coefficients of the monic modulus encoded in
base seven and the sum over the smooth stalks.

The checker adds the cusp terms and uses exact Newton identities and
weight-six reciprocity. It divides by the two linear roots and certifies
the slopes of the residual octic from the coefficient valuations.
