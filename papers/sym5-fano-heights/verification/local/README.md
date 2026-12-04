# Local arithmetic in the leading-term model

Run these commands from the manuscript root. Both comparisons use Python standard-library integer arithmetic and should produce no difference.

```sh
python3 verification/local/inertia.py | diff -u verification/local/inertia.txt -
python3 verification/local/torsion.py | diff -u verification/local/torsion.json -
```

The first program forms the quintic action of the integral Tate transvection at 11 and takes maximal minors after adjoining the Frobenius equations. It checks primal and dual for both representatives of the Frobenius shear, giving prime-to-11 fixed order 1620, with primary factors 4, 81 and 5. The diagonal 11-adic contribution separately uses Dummigan–Watkins, Proposition 4.2.

The second computes the Frobenius tests at 3 and 19 and enumerates fixed vectors modulo four for the primal lattice and its Tate dual. Each fixed space consists of zero and one element of order two. Passing from finite congruences to global torsion also uses the division-field and local inertia arguments. The ordinary prime comparisons at 3 and 5 use the Néron lattice in de Rham cohomology. The rank-two comparison at every coefficient prime, the global determinant formula, the unknown dyadic exponential volume and the regulator are separate inputs to equation (9). Finite enumeration supplies no value of any of them.
