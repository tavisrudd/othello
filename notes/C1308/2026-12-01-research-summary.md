# From cubic threefolds to a symmetric-fifth Selmer basis

**Research summary · November 29–December 1, 2026 · C1304–C1308**

On the rational elliptic curve **176c2**, two explicit algebraic cycles, each built from the lines on a different cubic threefold, account for **every class in the seven-adic Bloch–Kato Selmer group of the symmetric fifth**. This is the space of Galois cohomology classes satisfying the local conditions expected of the cycles. The two cycles form a basis even over the seven-adic integers. A separate working proof gives the matching analytic order, $\operatorname{ord}_{s=3} L(\operatorname{Sym}^5 E,s)=2$. The Selmer result is unconditional. The analytic argument has one specialist verification outstanding.

The second main example poses a different question. Over the fixed field $K=\mathbb Q(\sqrt{94})$, the cubic construction gives two independent classes on infinitely many elliptic curves. On one fibre, the signs of the L-functions and the known classes together predict **at least two more**. We have turned the search for those missing directions into explicit class-group and elliptic-curve calculations. We now have a specific Heegner point to test at 7 and 349.

## How a surface of lines produces an arithmetic class

The Fano surface $S$ parametrizes the lines on a smooth cubic threefold. In Hartlieb’s icosahedral pencil, the intermediate Jacobian is isogenous to the fifth power of an elliptic curve $E$. Five incidence maps send $S$ into $E^5$. Subtract its image under inversion, retain degree one on each elliptic factor, and alternate the five factors. Because degree-one cohomology is odd, the alternating correspondence selects **$\operatorname{Sym}^5 H^1(E)$**. This produces a homologically trivial codimension-three cycle. The Abel–Jacobi map can detect this cycle even though its ordinary cohomology class is zero.

C1305 checked that the projection of Fassina’s infinitesimal Fano calculation at the Fermat member is nonzero. It follows that on a very general complex elliptic fifth power this construction gives a nontorsion Abel–Jacobi image and a nonzero Griffiths class, a cycle that survives modulo algebraic equivalence. The proposed extensions to infinite Griffiths rank at transcendental $j$ and arbitrarily large geometric rank outside finitely many $j$ of bounded degree remain working arguments under C1306. [Geometric construction][projection] · [Scope of the family review][review]

C1307 supplied the first named arithmetic example, **324c2**. Reduce the projected cycle at 29, intersect it with two graphs of Frobenius, and push the intersection onto the remaining elliptic factor. After the degree-three isogeny the result is the point $(21,1)$ of order eleven. This gives an arithmetic test for a rationally defined cycle. The Fano surface’s Albanese variety also has ordinary Mordell–Weil rank ten over the rational function field and rank five at this fibre. [Frobenius certificate][seed] · [Albanese ranks][albanese]

C1308 certified a second example on the **$-19$ twist of 324c2**, this time by an order-37 evaluation at 31. The two classes give independent directions on the original fifth power over $\mathbb Q(\sqrt{-19})$. Finding a second rational direction on the twist itself requires another construction. The all-degree isogeny and trace argument proves that the marked pencil supplies exactly one rational line there. The census also classified cubics over $\mathbb Q$ whose intermediate Jacobian is rationally isogenous to a fifth power of a twist of 324c2. Only the untwisted and $-19$ cases occur, each with one cubic up to rational isomorphism. [Trace obstruction][obstruction] · [Polarization census][census]

## Why both classes on 176c2 span

For $E\colon y^2=x^3-x^2-77x+289$, take the reciprocal pencil parameters $z=-11$ and $w=729/z$. Take the normalized half-trace of each marked Fano cycle down to the rationals and use the marked elliptic isogenies to put both cycles on the same $E^5$. Writing $V_7(E)$ for the rational Tate module in the covariant convention, the space in question is $H^1_f(\mathbb Q,\operatorname{Sym}^5 V_7(E)(-2))$. Two calculations give the lower and upper bounds independently.

1. **Independence.** Frobenius graph evaluations at 23 and 97 give rows $(0,1)$ and $(3,*)$ modulo seven. Their determinant is $4\bmod 7$ independently of the final entry. A torsion check at 5 and the Hodge argument give two independent geometric Griffiths classes. The unit determinant also detects both classes in the integral Selmer lattice. [Two-prime certificate][two-prime]
2. **Spanning.** Seven-descent reduces the upper bound to two character components of a class group. A rigorous computation for an order-six Hecke character of an octic field encloses $|L(1,\psi)|^2$ between 0.859331516345 and 0.859331530000. The unit-index formula admits exactly one normalized rational value in that interval. The relative class-number formula then makes both seven-class components vanish. Two local equations bound the Selmer dimension by two, proving that the cycles form a $\mathbb Z_7$-basis. This argument requires no generalized Riemann hypothesis. [Unconditional basis theorem and certificate][basis]

**The analytic comparison has a different proof status.** For $L(s)=L(\operatorname{Sym}^5 E,s)$, the functional equation and the certified bound $40.146611<L''(3)<40.146971$ leave orders zero and two. To eliminate zero, the working proof carries a nonzero 29-adic Fano class to a biquadratic field. Assuming a nonzero central value produces a dual class whose local pairing contradicts global reciprocity. Three nonzero twist values bring the vanishing back to $\mathbb Q$. The internal referee requested major revision and specialist verification of the localized Shimura-cohomology comparison, including the integral boundary map at level raising. Securing that step would give equality of the analytic order and the Selmer dimension on this named curve. [Analytic proof][analytic] · [Referee assessment][referee]

## What persists in families and under stabilization

On the reciprocal family, **density one of positive integral parameters** give two rational cycles with independent geometric Griffiths classes. Up to height $H$, at most $O(\sqrt H\log H)$ parameters miss the good locus or the lower bound. The mechanism is visible on a Fricke subfamily over $K$. Conjugation exchanges the two marked curves, and the degree-three isogeny returns to the original curve. On the symmetric fifth, the resulting operator divided by nine squares to three. Since three is a nonsquare in $\mathbb Q_7$, the entire Selmer group is a vector space over $\mathbb Q_7(\sqrt3)$. One nonzero class forces a partner. The resulting examples occupy infinitely many geometric isogeny classes over this fixed field. Spanning is proved on 176c2. [Density estimate][density] · [Fricke symmetry][fricke]

| Fricke parameter over $K$ | Reduction at 7 | Sign of each descended factor | Arithmetic conclusion |
|---|---|---|---|
| $-230$ | Ordinary | $-1$ | Each factor vanishes at the centre. The total analytic order is at least two. |
| $0$ and $115$ | Supersingular and ordinary, respectively | $+1$ | Total analytic order is zero or at least four. Coefficient-field seven-parity, if true here, forces Selmer dimension at least four. |

The symmetric-fifth L-function over $K$ factors into two conjugate degree-six L-functions over $\mathbb Q$. The Fano pair gives a seven-adic Selmer lower bound of two in all three cases. The positive-sign fibres therefore give a precise prediction of missing classes without assuming that a second source has already been found. [Signs and parity hypotheses][parity]

**The reciprocal cubics also separate two birational invariants.** The sources of the 176c2 cycles have isomorphic rational Chow motives over $\mathbb Q(\sqrt{-11})$, yet they are nonbirational even over $\mathbb C$. The ratio of polarization determinants is $3^5$ under the marked comparison. Every isogeny between their intermediate Jacobians has degree three times a square, which even distinguishes their unpolarized integral Hodge structures. Whether their products with $\mathbb P^1$ are birational remains open. Guéré’s blowup comparison requires the full odd parts of the variety and centre to be concentrated in middle degree. The stabilized cubic has odd cohomology in degrees three and five, and an irregular surface centre has it in degrees one and three. At the product endpoint, the paired odd spaces with their Euler operator become isometric precisely when the rational quantum parameter $q$ is three times a nonzero square. Transporting the pairing through a blowup would require control of the parameter-dependent conjugation. [Polarization proof][polarization] · [Blowup hypotheses][guere]

C1304 concerns a **different pencil**. There the complex birational class of $X_t\times\mathbb P^1$ recovers the rational parameter up to sign outside a finite exceptional set, while every $X_t\times\mathbb P^2$ is rational over $\mathbb Q$. Even an exceptional geometric isogeny class contains at most six positive parameters. A single fixed eight-coordinate tangent calculation now works over the entire split smooth marking space. The parameter result also gives pairwise nonisomorphic abstract birational automorphism groups inside a common five-dimensional Cremona group. [Parameter recovery][recovery] · [Tangent argument and applications][c1304]

## The mirror-field descent and the next decisions

At the supersingular seed $t=0$, the remaining global calculation concerns seventh-power classes in two degree-96 fields. Both are cyclic sextics over the degree-16 field of a seven-torsion line. Class-field reflection exchanges a marked ideal-divisibility question with the search for a detecting character in the second, or *mirror*, field. Here the depth of a local unit measures how far it is congruent to one in the filtration at seven.

- **A complete valuation test.** For any proposed field element, one ideal in degree 16 and sixteen integer perfect-power tests decide whether its projected valuations outside $\{2,7,11,47,349\}$ vanish modulo seven. Huge norms can stay unfactored. Native Ergodis certified minimum-support repairs within finite candidate pools. Separately, exact valuation certificates excluded the entire product span of 4,096 shifts. Degree-seven isogenies on two-dimensional rational tori realize both the marked and the reflected Kummer problems. On the original base, geometrically connected pullbacks to rational parameter curves have genus at least twelve, which explains finiteness on each such curve. Full, independent 7- and 47-adic images on an infinite subfamily also give an inversion obstruction to producing the odd classes by normalized torsion evaluations. [Valuation test][valuations] · [Relation search][relations] · [Excluded span][shift-span] · [Torus and genus][torus] · [Division fields][division]
- **An exact elliptic reduction.** Put $B=E^{(-7)}$ for this seed. The residual symmetric fifth and $B[7]$ occur as the six- and two-dimensional constituents of a representation induced from a seven-isogeny character. This explains the choice of twist and has an analogue for $\operatorname{Sym}^{p-2}$ at other odd primes. Over the line field, the dual seven-isogeny Selmer group of the corresponding isogenous curve realizes the mirror classes of local depth at least eight. Two residue-field coordinates, at depths 13 and 19, cut out the required reflected space $R$. If $\dim_{\mathbb F_7}R\le6$, the symmetric-fifth Selmer dimension over $K$ is at most four. If $\dim R=4$, it is exactly two. We still need a global upper bound on $R$. [Representation and local maps][elliptic-descent] · [Exact comparison][ray]
- **A specific point to evaluate.** For the auxiliary elliptic curve $B/K$, both analytic and Mordell–Weil rank equal two. Its Tate–Shafarevich group is finite with trivial three-primary part. The two modular factors have certified central derivatives near 48.39 and 79.78. Gross–Zagier, applied to a genus-character sum of twelve complex multiplication (CM) points of discriminant $-231$, gives a nontorsion point which, with its Fricke translate, spans $B(K)$ up to finite index. Its real logarithm is certified with Fourier tail below $10^{-24}$. Recovering elliptic coordinates reduces to one integer multiplier. For multipliers 1 through 256, numerical reconstruction proposed 6,957 distinct abscissas and exact tests rejected them all. The search gives no exhaustive height bound. The Mordell–Weil group supplies two independent mirror directions of depth at least 31. The index of the specific Heegner pair at seven and its local residues remain open. [Heegner point, periods and replay][heegner]

  An independent search uses the soluble three-covering of the elliptic curve. Its ternary cubic is now minimal at every finite place. Six exact residue tests ruled out 119,390,824 primitive rows in the reduced six-coordinate box of radius twelve. [Elliptic rank and covering search][elliptic]

## Forward research agenda

1. **Evaluate the marked CM edge at 349.** The twelve terms reduce to two Frobenius orbits. Representatives can be chosen as the endpoints of one explicit horizontal 2-isogeny over $\mathbb F_{349^6}$. The quotient character lattice is saturated at seven. The marked Hecke operators isolate one residual line over $\mathbb F_{49}$. A degree-24 polynomial in $T_3$ kills the relevant normalization component and acts by 144 on that line, preserving the mod-seven residue. Two independent calculations identify the marked CM points on the genus-2,209 quotient. At its supersingular nodes, first derivatives distinguish all 48 isogeny branches at every midpoint. Both principal node divisors are explicit. They descend to the prime field. A Miller chain needs 144 and 157 function witnesses for the two residues, each of pole degree at most 8,838. An actual supersingular control gives a residue of order seven. Native multiplication now uses 1,880 sextic values for sections of fixed deck sign. A certified trace family spans 66 dimensions through eight infinity fibres. A new reference divisor keeps the witness degree bound and reduces the computation to one basis of 2,211 weight-two modular forms with 69 cusp conditions. A subspace of dimension 245 already satisfies them. On the genus-517 curve the four mixed chord forms generate 317 of the 612 weight-two directions under good-prime Hecke operators. Just 63 weight-two inputs with Hecke indices through 17 cover the Fricke-plus weight-four space and all of weights six, eight and ten. These supply every coefficient space needed by the two targets. The full 1,740-dimensional weight-four space needs index 45 in this construction. A separate pullback argument removes a factor of 32 from both target divisors, saving 422 ordinary Jacobian operations. The open calculation evaluates the sections on the cusp jets, elliptic fibres, marked points and node divisors, then executes the two chains. [Hecke orbit and product certificate](report--mixed-hecke-orbit.org) The local test at seven remains separate. [Modular sections](report--modular-miller-sections.org) A nonzero residue at seven proves surjective elliptic localization. A point strict at seven and nonzero at 349 detects the original ramified-line ideal. Inferring nonvanishing of the conductor-20 mirror ray class from that point requires a further marked lift. A direct calculation of the conductor-20 ray class would decide whether the marked-field witness exists. For the elliptic curve, any certified upper bound of five on the classical seven-Selmer dimension would prove that the entire seven-primary Tate–Shafarevich group vanishes. [Torus calculation][toric] · [Marked CM points][cm-points] · [Principal divisors][divisors] · [Bounded evaluation][bounded-miller] · [Two-place criterion][witness]
2. **Close the named 176c2 analytic proof.** Seek specialist scrutiny of the localized comparison independently of the mirror calculation. A subsequent target is the determinant of the Beilinson–Bloch height pairing of the two explicit cycles, to compare with $L''(3)/2$ after the required period and local normalizations. [Comparison to verify][localized]
3. **Find the additional geometry.** A rank-four upper bound at $t=0$ would still need two further independent characteristic-zero classes for equality. Seek a second cycle construction on that fibre, use ordinary $t=115$ as a comparison, and complete C1306’s family-level review before claiming broader exact ranks. On the $-19$ twist, the remaining quadratic-transfer search over $\mathbb Q(\sqrt{-3})$ has 74 lattices to test. [Remaining transfer problem][transfer]

[projection]: ../C1305/report--fifth-symmetric-power.org
[review]: ../C1306/index.org
[seed]: ../C1307/report--frobenius-intersection.org
[albanese]: ../C1307/report--mordell-weil.org
[obstruction]: report--isogeny-trace-obstruction.org
[census]: report--rational-cubic-isogeny-class.org
[two-prime]: report--rational-pair-97.org
[basis]: report--unconditional-selmer-basis.org
[analytic]: report--joint-frobenius-and-period.org
[referee]: report--analytic-rank-referee.org
[density]: report--rational-pair-review.org
[fricke]: report--fricke-cycle-pair.org
[parity]: report--positive-fibre-parity.org
[polarization]: report--reciprocal-polarizations.org
[guere]: report--guere-and-reciprocal-partners.org
[recovery]: ../C1304/report--cofinite-parameter-recovery.org
[c1304]: ../C1304/index.org
[valuations]: report--degree-sixteen-support.org
[relations]: report--targeted-prime-relations.org
[shift-span]: report--mirror-pencil-obstruction.org
[torus]: report--torus-curves-and-base-change.org
[division]: report--adelic-inversion.org
[elliptic-descent]: report--quadratic-elliptic-selmer.org
[ray]: report--natural-isogeny-ray-kernel.org
[elliptic]: report--elliptic-rank-two.org
[heegner]: report--heegner-point.org
[witness]: report--fixed-tate-witness.org
[localized]: report--localized-comparison.org
[transfer]: report--quadratic-fano-transfers.org

[toric]: report--marked-hecke-and-miller.org
[cm-points]: report--marked-cm-coordinates.org
[divisors]: report--principal-miller-divisors.org
[bounded-miller]: report--bounded-miller-at-349.org
