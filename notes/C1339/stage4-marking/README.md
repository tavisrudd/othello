# Native edge-map replay

The replay tests both markings of the z-source and w-source at
23, 47 and 53. It uses the smallest positive root of s_z² = −11 at
each prime, and s_w = 27/s_z. The certificate records one line and
its image under the map q ↦ 2q for each source and prime. An affine
point is represented by its two coordinates on the source short
Weierstrass model, and `None` denotes the elliptic origin.

From the Othello root, use the compiler from the pinned native shell.

```sh
nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-marking/replay.sh --check
```

The script uses the compatible prebuilt Ergodis rlib selected by
`ERGODIS_RLIB` or its default path in the script. With the default
library and compiler, `--generate` writes the certificate to stdout.
The checker validates the bundle with SHA-256 and compares the
regenerated output byte for byte. It writes its compiled executable
and temporary output outside the repository.

Ergodis computes the exact ranks of the 350 by 210 gradient
coefficient matrices. Full rank means the gradients span all
degree-six forms after multiplication by degree-four monomials, so
they cannot have a common projective zero over an algebraic closure.
The script also checks the root elliptic discriminant factors,
every line's row rank and its cubic residuals. It enumerates graph
lines in lexicographic order of the two (x)-slopes, then the
(y,w) pairs at the two basis points, stopping at the first valid
line with all ten edge evaluations defined and a based ordinate
that distinguishes the signs. The cubic restriction is checked at
three finite projective parameters and infinity.

For each edge, Ergodis solves the change of basis to (L_y,L_w)
and interpolates the residual cubic used in Paper B's elliptic
identification. The native driver evaluates the incidence chord by
reducing the ordinate modulo the quadratic for its two (L_y/L_w)
values. When the conic intersections split, it checks the result by
evaluating the two residual points separately and adding them on the
root curve. The driver checks every computed edge point on that
curve. Raw base values come from the Stage 3b exact base calculation
and are checked on the same curve. It compares both the raw stars
and the based stars using the inverse label permutation and elliptic
subtraction. The certificate tests the sign on six marked pairs.
The separate report proves the equality in rational Chow.
