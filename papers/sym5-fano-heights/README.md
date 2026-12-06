# Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24852205-blue.svg)](https://doi.org/10.5281/zenodo.24852205)

Tavis Rudd · December 2026 · Draft

[Manuscript (PDF)](sym5_fano_heights.pdf) · [Verification and replay](verification/README.md) · [Computational claim map](verification/claim-map.json)

**For the symmetric fifth power of the elliptic curve 176c2, the ratio of the central second derivative of the L-function to the height determinant of two explicit algebraic cycles agrees with the rational number 1/(2¹³·11³) to 44 digits, with every geometric input to the height computation proved.** With $`R`$ the Beilinson–Bloch height determinant of two Fano surfaces on $`E^5`$ and $`\Omega`$ the primitive period,

```math
q=\frac{L''(\mathrm{Sym}^5 E,3)}{2\Omega R},\qquad \left|\frac{q}{q_0}-1\right|<5.08\times10^{-45},\qquad q_0=\frac{1}{2^{13}\,11^{3}} .
```

The height calculation covers both marked traces throughout the closed dyadic disk, including its two anchor limits. The displayed analytic bound uses the functional equation and the primitive period.

> To our knowledge, this is the first numerical test of the Beilinson–Bloch leading-term prediction for a motive whose rational Hodge realization is simple and has level greater than one, in which the predicted complex central leading coefficient and the global height pairing on explicitly constructed homologically trivial cycles of codimension greater than one are evaluated independently.
>
> To our knowledge, no earlier numerical comparison of a central second derivative with a 2×2 Beilinson–Bloch height determinant of algebraic cycles has been published.

## A family theorem

**The same two Fano cycles give Bloch–Kato Selmer rank at least two for the symmetric fifth power of density one of the curves in the Fano family.** For every rational parameter $`u`$ in the smooth family open with $`u-7\in p\mathbf Z_p`$ at $`p=5,23,97`$, in particular for every $`u=7+11155n`$ there, the Abel–Jacobi classes of the specialized cycles are independent in $`H^1_f(\mathbf Q,\mathrm{Sym}^5V_7(E_u)(-2))`$. Among rational parameters of height at most $`H`$, at most $`O(H^{3/2}\log H)`$ fail. The mechanism: the mod-7 classes spread over the family as classes in $`H^1(U,\mathrm{Sym}^5E_U[7](-2))`$, which cut out a finite Galois cover of the parameter line; independence holds at every parameter whose specialization has full Galois image, and quantitative Hilbert irreducibility (Zywina) bounds the exceptions by $`O(H^{3/2}\log H)`$. The Bloch–Kato conjecture then predicts a central zero of order at least two for almost every curve in the family.

## What is proved, assumed and open

- **Proved.** The only nonzero finite height entry is $`(496/45)\log 11`$, on the second diagonal. The mixed entry is proved: the models at the exceptional fibre glue to a global model with compact cup $`144`$, and the normalized mixed frame contributes $`144\log 11`$. The diagonal frames are dyadic units. With their target orders at three and eleven, transport of the two normal functions gives $`R=128422088.586074980635\ldots`$. The computed Tamagawa factor $`c_{11}=1620/1331`$ accounts exactly for the $`11^3`$ in $`q_0`$. The factor $`2^{13}`$ is not yet explained: it depends on the undetermined dyadic volume and global lattice data.
- **Proved, for the named finite realizations.** Since $`5S_5\subseteq S'_5\subseteq S_5`$ for the primal and dual Selmer lattices at five, $`j_5`$ is the codimension of $`S'_5/5S_5`$ in $`S_5/5S_5`$. Specialization at 181 detects the first named cycle modulo five and shows that it spans $`S'_5/5S_5`$, so $`j_5=1`$ in rational rank two, independently of the real ratio.
- **Proved assuming finiteness.** If the primal and dual five-primary Bloch–Kato quotients are finite, five times the cup polarization gives a perfect alternating pairing on the primal quotient, so its order is a square.
- **Assumed for the exact criterion.** The arithmetic equivalence below uses the stated realization, nondegeneracy, finite-index and finiteness hypotheses.
- **Independent of the heights.** The enclosure of $`L''(3)/(2\Omega)`$ has relative radius below $`5.08\times10^{-45}`$, and below $`3.21\times10^{-49}`$ using the companion paper's theorem $`L(3)=0`$.
- **Open.** The absolute dyadic volume, the dyadic dual index, the remaining cycle indices and group orders, and rationality of $`q`$ and its exact equality with $`q_0`$.

## The exact leading-term criterion and the dyadic prediction

Under the realization and finiteness hypotheses, the normalized leading-term formula holds exactly when

```math
q\,I^2=\frac{810}{1331}\,2^{k_2}\,J\,s,
```

where $`I`$ is the saturation index of the cycles, $`J=5\cdot2^{j_2}`$ compares the primal and dual lattices, and $`s`$ is the product of the Bloch–Kato group orders. The arithmetic side is a unit at seven. The finite-index realizations give $`I=180N`$ with integral $`N`$, independently of the numerical agreement. At $`q=q_0`$ the factors $`11^3`$ cancel and $`180^2`$ absorbs the full $`3^4`$, leaving

```math
N^2/s=2^{10+k_2+j_2}.
```

The computed five-primary index cancels the remaining explicit factor of five. The criterion still requires $`v_5(N)=v_5(s)/2`$. At two, square order of the two-primary group would force $`k_2+j_2`$ to be even if the leading-term equality holds at $`q_0`$. This parity prediction remains open.

## A second fibre

The two Fano cycles give independent classes in the rational Bloch–Kato Selmer group of $`\mathrm{Sym}^5V_7(E_u)(-2)`$ on the smooth family open throughout the progression $`u=7+11155n`$. They also give a Selmer lower bound of two for density one of rational parameters. For $`u=a/b`$ in lowest terms with $`b>0`$, at most $`O(H^{3/2}\log H)`$ parameters with $`\max(|a|,b)\le H`$ lie outside the smooth open or fail independence.

At $`u=3/2`$, a different curve $`E_{3/2}:y^2=x^3-3024x-26136`$ of conductor $`150336`$, their Abel–Jacobi classes are independent in the Bloch–Kato Selmer group of $`\mathrm{Sym}^5 V_7(E_{3/2})(-2)`$. The proof is the fixed-line Frobenius-graph method of the companion paper, applied at the primes 167 and 223, where the $`2\times2`$ matrix of the two cycles has determinant $`20\not\equiv0\pmod 7`$. So the Selmer rank is at least two; there is no descent at this fibre, so no upper bound is proved, and the rank could exceed two.

At this fibre the global height matrix of the two full traces is negative definite. In the family frames its finite entries, in the order $`AA,AB,BB`$, are $`46656\log 3,\ 144\log 11,\ 384\log 3-(3040/9)\log 29`$. Adding the real heights gives $`R_{3/2}\in[231288910.339036595154,231288910.339036595155]`$. The positive minimal discriminant puts a factor of eight in the integral symmetric-fifth period, giving $`\Omega_{3/2}=2.59451517164063688053\ldots\times10^{-6}`$.

With the stated PARI local data, the direct certificate at cutoff $`10^{10}`$ places the uncompleted second derivative in $`[19.9223413490180512,19.9371769087665243]`$. The central value lies in $`[-4.251303,4.251293]\times10^{-10}`$. Exact central vanishing is open. If it holds, the positive second derivative and root number $`+1`$ give analytic order exactly two.

The quotient $`L''(3)/(2\Omega_{3/2}R_{3/2})`$ lies in **[0.0165996662656953503, 0.0166120275306880102]**. Under the rank-two leading-term hypotheses, its predicted square class is 29 times a divisor of 30. Both 289/17400 and 405/29³ have this shape and fit this direct enclosure. Rationality and the exact value remain open. [Second-fibre verification](verification/family-heights/README.md)

This is not yet a test of the leading-term formula at this fibre: the quotient is known to about four digits, and more than one rational of the predicted shape fits. A sharper certified $`L''(3)`$ is in progress. Two checks are independent of that precision: the order at $`s=3`$ is exactly two if $`L(3)=0`$, since $`L''(3)`$ is certified nonzero; and the height matrix is negative definite, the sign the Hodge index conjecture predicts for homologically trivial cycles in codimension three.

## Reproducing the results

From this directory, `make release-check` builds the manuscript, compares its PDF with a fresh pinned build, checks the portable finite certificates and runs the fast Green, analytic endpoint and arithmetic checks. The [verification guide](verification/README.md) covers dependencies, the full Green continuation and the native geometric replays.

## Citation

Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power
of an Elliptic Curve*, draft, December 2026, DOI
[10.5281/zenodo.24852205](https://doi.org/10.5281/zenodo.24852205). The repository
is `tavisrudd/sym5-fano-heights` on GitHub.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
