# A rigorous coefficient-tail cutoff

The following is a conservative tail bound for the symmetric-fifth
central value of the curve [0,0,0,-3024,-26136]. It is conditional on
analytic continuation, the positive functional equation, and the actual
local factors specified below. It does not bound numerical quadrature,
rounding, or any coefficient-generation error.

Set `N = 317499070821433344` and `Q = sqrt(N)/(2 pi)^3`. As in C1345,
let `Phi(z) = Q^z Gamma(1+z) Gamma(2+z) Gamma(3+z) L(3+z)`.
Then `Phi(0) = 2 L(3)`. With `m` included coefficients, the rotated
contour bound in C1345 for the omitted contribution to Phi(0) is

```
2*729 * Q^c * c!*(c+1)!*(c+2)!
--------------------------------------------------------- .
3*pi*theta * c * cos(theta)^(3*c+6) * m^(c-1)
```

Here `theta = pi/20` and integer `c >= 1`. Its coefficient hypothesis
is `|a_n| <= d_6(n)n^(5/2)`. Hasse proves it at good primes. PARI
2.17.3 `lfunsympow` reports bad reciprocal Euler factors `1`, `1`, and
`1/(1-T)` at 2, 3, and 29 respectively; these also obey the coefficient
bound. At 29 the node is also checked directly: translating the double root 15 to zero gives tangent cone y² = 16x², so the reduction is split multiplicative. The one-dimensional inertial invariant in the fifth symmetric power then has eigenvalue one. The factors at two and three remain software-derived inputs. This check does not prove analytic continuation or the functional equation.
For reproducibility, run the command below and inspect the bad-factor list
in the first output component:

```
printf '%s\n' 'E=ellinit([0,0,0,-3024,-26136]); print(lfunsympow(E,5));' | /nix/store/3zjg4rmw71l431zv6s4z5jpvlikqjg5h-pari-2.17.3/bin/gp -fq
```

The exact-rational check uses `3.14 < pi < 22/7`, `sqrt(N) < 564000000`,
`Q < 2300000`, `cos(pi/20) > 49/50`, and
`2*729/(3*pi*(pi/20)) < 1080`. At `c=20` and `m=24,000,000,000`, it
proves the omitted contribution to `L(3)` is less than `1.5e-9`. Run
`python3 notes/C1349/central-error/check.py`. This deliberately loose
cutoff is an upper bound sufficient for the *coefficient tail alone*,
not a required minimum; it does not establish an eight-digit enclosure.

At the SYMPOW recipe's 1,890,058,240 terms the same C1345 bound,
evaluated approximately and optimized over integer c, is about 7.8e4
for Phi(0) at c=8. Thus this bound cannot certify that recipe's error;
it does not disprove a sharper estimate or the recipe's accuracy.
