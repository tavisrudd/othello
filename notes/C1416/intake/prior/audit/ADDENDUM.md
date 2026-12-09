---
title: "Symmetric seventh powers: adversarial audit and extensions"
subtitle: "Research addendum to the Sym7 packet | 8 December 2026"
author: "Research notes prepared for Tavis Rudd"
geometry: margin=1in
fontsize: 11pt
---

## Executive conclusions

The previous packet is a valid research reduction subject to the mathematical review and imported hypotheses stated there. It does **not** establish a characteristic-zero primitive symmetric-seventh cycle. The most important additional results are:

1. A uniform obstruction to the standard étale Prym sheet-parity construction for **every odd weight $m=2r+1\ge7$**, not just seven.
2. A new restriction on the proposed compatible family: the precise root elliptic family has a 14-dimensional weight-eight parabolic representation. Exact point counts at 7 give **one** Frobenius eigenline of eigenvalue $7^4$ and **one** of eigenvalue $-7^4$; no other eigenvalue becomes $7^{4f}$ over a finite residue extension. Consequently a compatible rational half-trace family over this base has at most one rational Tate direction in its geometric cohomology, and at most two after any constant-field extension. This is a necessary condition, not a proof of existence or a no-go theorem.
3. Eight new arithmetic detector certificates, including the much smaller $p=71,\ell=29$ period-three detector and $p=2039,\ell=167$ period-two detector, both with rational markings and cyclic local targets.
4. Exact minimal orbit sizes for nonzero residual vectors: $\ell^2-1$ for the weight-seven lattice at all certified coefficient primes. The integral-to-rational detector now works over arbitrary number fields of degrees below that threshold, even with nonsolvable normal closure.
5. A single local graph calibration at $43$ extends uniformly to odd weights through 13, and gives a sufficient (but no longer exhaustive) test at weight 15. All-depth amplification remains conditional on new geometry in each weight.
6. The symmetric-seventh L-function of 176c2 has conductor $2^{16}11^7$ and sign $-1$, using published local root-number formulas and automorphy. Thus its analytic rank is positive and odd. This supplies independent motivation for a rational weight-seven seed but no algebraic cycle, Selmer rank or exact analytic rank.

The original archive is retained byte-for-byte at the member level. This addendum supersedes the original on scope, terminology and newly established numerical facts. All the supplied computations were replayed. The proofs are original exploratory derivations using standard results, not a referee's validation. No priority claim is made.

## 1. Red-team audit of the original packet

### 1.1 Exact replay and trust boundary

The archived files pass all six original SHA-256 checks. `python verify.py` reproduces `results.json` exactly. A separately mounted PDF had different bytes from the verified archive PDF, so this packet uses the latter, without assuming the difference is mathematical. The original TeX and verifier agree with their archive hashes. The original result ledger is historical; the new `LEDGER.md` takes precedence.

The original verifier checks finite arithmetic, not a geometric proof. It does not implement any characteristic-zero threefold, prove cycle-class functoriality, prove the modular/Kummer independence theorem, or establish a compatible family. Its path-search routine retains one path per endpoint at each step. This verifies the specific displayed paths but is not an exhaustive certificate excluding other admissible paths, and need not find the shortest *admissible* return. No absence or minimality claim should be based on it.

### 1.2 Primitive projector, integral detection and algebraic equivalence

The alternating geometric projector on $E^m$ for odd $m$ is the correct symmetric tensor projector on the all-$H^1$ summand (Koszul signs). Its denominators are prime to $\ell$ when $m<\ell$. On $\mathrm{CH}^{r+1}$ it kills the geometric cohomological class in degree $m+1$, leaving a well-defined first integral Hochschild–Serre class on the projected summand. This projection is essential; applying rational coefficients before detecting the finite-field class would destroy the torsion information.

The graph correspondence is a symmetric pairing on the tensor realization, not the alternating cup pairing itself. Transposing geometric factors introduces a Koszul sign. The normalized scalar is only meaningful in compatible tensor and Tate bases, but its invertibility is independent of the choice. The original 105-matching reduction and calibration replay. At 43 the quadratic residue field contains a genuine anti-invariant line. The graph contraction detects precisely the invariant part in weight seven. A nonzero marked class without this check is insufficient.

A minor correction to the original statement about group sums: multiplying by the prime-to-$\ell$ cofactor of the elliptic group order gives a **nonzero test** on the $\ell$-primary subgroup, not necessarily the literal primary projection. To obtain the latter multiply additionally by the inverse of that cofactor modulo the primary exponent, or use the CRT idempotent.

The level-seven irreducible Hodge constituent cannot be reached by a map from $H^1$ of a curve. Thus the rational AJ class vanishes on algebraic equivalence. The product-dominated-threefold argument uses the first AJ product formula and lower Hodge level: it is a statement about the projected AJ realization, not necessarily about the whole Griffiths group or rational Chow vanishing. The same argument works for $r$-fold-dimensional product-dominated cycles in weight $2r+1$, provided all factors have positive dimension, each less than $r$. In a Pontryagin product expand by inversion parity; a term with two homologically trivial factors is in filtration at least two, while a term with one odd factor has lower level. This is not an obstruction to arbitrary non-product-dominated varieties.

### 1.3 Global torsion and local conditions

At 11 the minimal discriminant valuation is 3 and the node is split. This supplies a transvection for the coefficient primes in this packet. The irreducible Frobenius witnesses are exact. Two distinct transvection fixed lines generate $\mathrm{SL}_2$ over the prime field, and the cyclotomic determinant is surjective over $\mathbb Q$. The original solvable-normal-closure proof is sound: any solvable quotient kills the perfect subgroup $\mathrm{SL}_2$, which contains $-I$. For odd weight with the Tate twist the center acts nontrivially. Absence of residual invariants gives integral $H^1$ torsion-freeness. Section 4 strengthens this substantially.

The passage from finite local cohomology to nonzero rational *global* AJ is conditional on compatible integral specialization of the actual cycle. Rational local $H^1$ at a good prime away from $\ell$ is zero by weights; there is no conflict. At the coefficient primes used here (good reduction), geometricity gives $H_g^1$ and the absence of crystalline Frobenius-fixed vectors of the Tate dual gives $H_g^1=H_f^1$. At other places rational local cohomology vanishes by weight, inertia and local duality for the self Tate-dual representation. For potentially multiplicative reduction the inertia-invariant line has cyclotomic exponent $r+1$, possibly with a quadratic character. These standard comparison statements are applications of the cited theory, not consequences of point counts. Avoid applying the good-reduction argument at a coefficient prime of bad reduction.

### 1.4 Geometric parity bound: centering and scope

The sheet-flip proof works for the natural **weighted** parity difference (including when the special subvariety splits). One must not infer a theorem about arbitrary components of unequal degrees. The original parenthesis permitting translation needs a qualification: exact rational Chow vanishing is proved for an exactly centered map $\psi\circ\iota=-\psi$. A constant can be removed over the algebraic closure. Translating back preserves algebraic-equivalence classes and the relevant rational AJ class, but not necessarily exact equality in the Chow group. The improved theorem in Section 2 states this explicitly.

The modular Prym construction in the original packet is not a surviving geometric candidate. Its degree-287 subsystem is excluded by the parity bound, regardless of oldform multiplicities. Its numerical data are not a claim of an algebraic seed. Neither the eta search nor the possible nonstandard components were exhaustively classified.

### 1.5 Transfer theorem: imported assumptions must be weight-independent

The same path and Kummer splitting fields are plausible and natural for all odd weights because the twist on the primitive tensor realization acts by $-1$. But separate the curve-level isogeny and twist identity from any identity proved specifically for Fano cycles. The all-depth Sym5 paper's hypotheses (H1)–(H3) must be specialized to the precise modular path, quadratic twist, field of definition and Kummer statements that do not depend on weight. These proofs were not independently replayed. A geometric family must satisfy integral specialization, half-trace and transport compatibility, and the residue endpoint identification. An isolated class on 176c2 does not establish this.

Conditional on these hypotheses, nonzero orbit vectors in each irreducible signed-permutation layer give injections; distinct irreducible dimensions give a direct sum by semisimplicity on finite sums. No cumulative Kummer disjointness is required for this conclusion. The minimum-field formula from the optimal-fields paper applies to each specified layer only. It does not establish global optimality across layers or the full Selmer group. The bound $2\cdot2^a a^3$ and rank $a+1$ remain conditional. The variable $a$ denotes a requested number of independent tower classes, not the symmetric-power weight.

## 2. A uniform obstruction in every odd weight at least seven

**Theorem (standard étale Prym parity obstruction).** Let $r\ge3$, $m=2r+1$, and $X\to C$ be a connected étale double cover of smooth projective curves in characteristic zero. Let $g^r_d$ be a base-point-free linear subsystem with generically reduced divisors. Form the natural two sheet-parity weighted cycles, pushed to $E^m$ by summing the images of the lifted points under a map $\psi$ factoring through the Prym up to translation. Neither the natural parity difference in odd degree nor the individual parity cycles in even degree can produce a nonzero primitive rational AJ class in weight $m$. This assertion concerns the standard construction only.

**Proof.** Work over an algebraic closure and center $\psi$ so that $\psi(\iota P)=-\psi(P)$. On the ordered lift locus the weighted difference is odd under each of the $d$ individual sheet flips. The cover is étale; parity is the norm-fibre component character. Push to $(E^m)^d$ and apply its product of individual inversion-odd projectors. Pullback under addition of the degree-$m$ Chow–Künneth projector on $E^m$ has block degrees whose sum is $m$: this follows from commutation with multiplication by 2, whose eigenvalues on the Chow motives are the distinct powers of 2. Odd block degree is at least one in every block. For $d>m$ the composition is zero, and transposition gives exact centered Chow vanishing of the primitive parity difference. If $d$ is even, simultaneous flip preserves each parity union and corresponds to total inversion; each has zero odd projection, up to translation modulo algebraic equivalence.

It remains to treat odd $d\le 2r+1$. The linear series defines a map to a nondegenerate curve in $\mathbb P^r$. Its degree onto the image divides $d$; if greater than one it is at least three, so $d\ge 3r>2r+1$, impossible. The map is birational onto its image. Castelnuovo's genus bound is monotonic in $d$. At $d=2r+1$, write $d-1=q(r-1)+\epsilon$, $0\le\epsilon<r-1$. The bound is $\binom q2(r-1)+q\epsilon=r+3$ (for $r=3$, $q=3,\epsilon=0$; for $r\ge4$, $q=2,\epsilon=2$). Hence

$$\dim\operatorname{Prym}(X/C)=g(C)-1\le r+2<2r+1.$$

If the pushforward has dimension less than $r$ it vanishes as an $r$-dimensional cycle. Otherwise the relevant AJ correspondence factors through the Prym, whose cohomology has Hodge level at most its dimension (by the Hodge decomposition of an abelian variety). It cannot reach the irreducible level-$m$ constituent of $E^m$. The projected rational AJ is zero. Finally translations preserve algebraic equivalence and hence do not change this projected rational AJ. QED.

The case $r=2$ is exceptional: the plane quintic has genus six and the Prym has dimension five. This is exactly where the simple parity-degree and dimension obstructions meet without contradiction. The theorem does not exclude ramified covers, non-linear families of divisors, higher-dimensional bases, special monodromy components with lower character support, or non-Prym geometry. It also does not assert vanishing of the AJ kernel in Griffiths groups.

## 3. Arithmetic detectors at higher odd weights

Write $T_m=\mathrm{Sym}^{2r+1}T_\ell(E)(-r)$ with $m=2r+1<\ell$. Suppose the good Frobenius roots are distinct mod $\ell$, with $\alpha\equiv1$ and $\beta\equiv p$. The residual eigenvalues are $p^{i-r}$, $0\le i\le m$. Write $s_j=\alpha^j+\beta^j$, computed by the quadratic recurrence. Pairing complementary exponents gives

$$\det(1\pm F)=p^{-r(r+1)/2}\prod_{j=0}^r((p+1)p^j\pm s_{2j+1}).$$

Indeed each paired eigenvalue product is $p$ and the paired sum is $p^{-j}s_{2j+1}$. The ordinary cup pairing is alternating; the symmetrized Frobenius graph form pairs $u,v$ by $\pm(\beta-\alpha)/2$. Contracting $r$ pairs of the normalized word $u^{r+1}v^r$ leaves $u$ with coefficient $\pm(\beta-\alpha)^r/\binom{m}{r}$. There are $2^r$ contributing words. The calibration product with one point of order $\ell$ and $r$ graph divisors yields composite coefficient $\pm(\beta-\alpha)^{2r}/\binom{m}{r}$, a unit. The graph sum has $m!/(2^r r!)$ oriented matchings. This is valid for all these weights, with the stated integrality condition. The same reasoning applies over the quadratic residue field if the squared eigenvalues remain distinct.

At $p=43,\ell=17$ the residual order of $p$ is eight. The exact valuations give the following table; $C_n$ denotes a cyclic group of order $n$.

| Weight | Base-field integral $H^1$ | Quadratic integral $H^1$ |
|---:|:---|:---|
| 1 | $C_{17}$ | $C_{17}$ |
| 3 | $C_{17}$ | $C_{17}$ |
| 5 | $C_{17}$ | $C_{17}$ |
| 7 | $C_{17}$ | $C_{17}^2$ |
| 9 | $C_{17}$ | $C_{17}^3$ |
| 11 | $C_{17}$ | $C_{17}^3$ |
| 13 | $C_{17}$ | $C_{17}^3$ |
| 15 | $C_{17}\oplus C_{289}$ | $C_{17}^3\oplus C_{289}$ |

For weights 3 through 13, the $+1$ descent group is cyclic and the graph contraction detects it exactly. At weight 15 another $+1$ line survives, so graph nonzero is sufficient but not necessary. The extra unbalanced word has zero contraction; the central line is still detected. The weight-one row is only an arithmetic check, not a Griffiths-group result. For weights at least 17 the integral projector has denominators divisible by 17 and this direct proof is not applicable.

Thus 43 is already a universal period-one arithmetic detector through weight 13. If a compatible characteristic-zero family is found in any such odd weight, the previous tower machinery can be applied subject to its imported field hypotheses. This is not a construction of any of those families.

## 4. Stronger residual torsion certificate, including nonsolvable fields

**Proposition.** Suppose $\bar\rho_\ell(G_{\mathbb Q})=\mathrm{GL}_2(\mathbb F_\ell)$, $m=2r+1<\ell$, and $m(m-1)(m-2)<\ell(\ell-1)$. For $W=\mathrm{Sym}^m\mathbb F_\ell^2\otimes\det^{-r}$ the minimum orbit size of a nonzero vector is $\ell^2-1$ (assuming $\ell\ge5$). Consequently, if $[K:\mathbb Q]<\ell^2-1$, then $W^{G_K}=0$ and $H^1(K,T_m)$ is $\ell$-torsion-free. The same conclusion holds whenever $\ell-1$ does not divide $[K:\mathbb Q]$, independently of the size bound.

**Proof.** The center acts by $c^{m-2r}=c$, hence freely on nonzero vectors. The exact vector stabilizer projects isomorphically to the projective stabilizer of its line in $\mathrm{PGL}_2$: for any projective line-preserving transformation its scalar lift can be uniquely adjusted to fix the vector. View the line as a binary form of degree $m$, and consider the distinct geometric roots. If there is one root, it is rational and its projective stabilizer is the Borel of order $\ell(\ell-1)$. If there are two distinct roots, the group preserving the unordered pair is contained in the split or nonsplit torus normalizer of size at most $2(\ell+1)$. If there are at least three, choose three distinct roots; their ordered images uniquely determine a Möbius transformation, so the group has size at most $m(m-1)(m-2)$. The largest possible stabilizer is thus the Borel, attained by a pure power. Orbit–stabilizer yields $|\mathrm{GL}_2|/(\ell(\ell-1))=\ell^2-1$. Any invariant vector over $K$ forces its orbit size to divide the extension degree by the stabilizer fixed-field relation. Center freeness also forces every orbit size divisible by $\ell-1$. The long exact sequence for multiplication by $\ell$ gives torsion-freeness. QED.

For $m=7$ this yields thresholds 288 at 17, 840 at 29, 960 at 31, 3720 at 61, and 27888 at 167. Full residual image follows from the transvection and the supplied irreducible Frobenius witnesses. This can materially broaden the search for a single char-zero seed: no solvable normal-closure condition is needed below the threshold. The earlier solvable-field argument still covers arbitrarily large solvable extensions. Neither criterion asserts torsion-free $H^1$ over all number fields.

## 5. New period-two and period-three detectors

Let $w=-729/11$, and $g_t(U)$, $a(t)$, $b(U)$ be the polynomials in the original packet. The period-one numerator factors as $2^9 3^{19}5\cdot43$, so 43 is the only admissible period-one prime apart from excluded bad/degenerate primes. For periods two and three, eliminate intermediate parameters by resultants. Primitive clearing of denominators is used in the supplied symbolic calculation. The period-two new large prime factors are 2039, 14741 and 105649; the period-three resultant has additional prime factors, from which the certificates below were selected. Full factorizations are in `symbolic_results.json`. Factorization supplies candidates only: every accepted return has direct path, derivative, marking, twist, local valuation and residual-image checks.

| $p$ | $\ell$ | Period | Returning parameter path |
|---:|---:|---:|:---|
| 71 | 29 | 3 | 37, 40, 48, 37 |
| 2039 | 167 | 2 | 1602, 1730, 1602 |
| 683 | 61 | 3 | 120, 67, 559, 120 |
| 4423 | 911 | 3 | 1140, 1628, 2327, 1140 |
| 8317 | 227 | 3 | 2202, 3335, 1964, 2202 |
| 11069 | 181 | 3 | 940, 7624, 5157, 940 |
| 105649 | 89 | 2 | 47956, 80703, 47956 |
| 598427 | 1217 | 3 | 271946, 404683, 429225, 271946 |

In every row all edges have nonzero derivative and nonzero twist factors, the product of edge squareclasses is a square, and the starting parameter is a nonzero square. Both base and quadratic residue targets in weight seven are cyclic of order $\ell$. The first two are most useful: $71$ is a cheaper finite-field test than 653 and $2039$ activates even depths. The other rows give independent options if the eventual geometric family has bad reduction at the smaller primes. No enumeration is claimed exhaustive; larger resultant factors were not searched fully. The certificates in `upgrade_results.json` are direct, exact checks.

Conditional on a single family having the required nonzero specializations, repeated periods cover multiples of two or three, respectively. One can combine the resulting independent *rational Griffiths* constituents (distinct dimensions) from different detector primes. One cannot infer an injective direct sum into one fixed $\ell$-adic Selmer realization merely by combining certificates with different $\ell$; that requires a common realization or an additional independence theorem. In particular periods two and three do not cover depths coprime to six. The main all-depth route remains 43.

## 6. New global-family gate: exact parabolic cohomology

This is the highest-leverage geometric upgrade. It is a test of the **specific rational one-parameter family**, not of arbitrary isolated cycles on 176c2.

### 6.1 The necessary Tate direction

The root family from the all-depth paper is

$$R_t: y^2=x^3+A(t)x+B(t),$$

$$A(t)=-27(t-5)^2(t+3)(t+27),$$

$$B(t)=54(t-5)^3(t+27)(t^2+18t-27).$$

Its discriminant is $2^{12}3^{12}t(t+27)^2(t-5)^6$ and $j=(t+27)(t+3)^3/t$. The singular fibres of the rational elliptic surface are $I_1$ at 0, $I_3$ at infinity, $II$ at $-27$, and $I_0^*$ at 5. This follows from the local valuations of the minimal model (at infinity use $x/t^2,y/t^3$); the same types persist at primes greater than 5. Let $j_U:U\hookrightarrow\mathbb P^1$ remove those four points, and write $\mathcal V=R^1 f_*\mathbb Q_\ell$. Use geometric Frobenius on cohomology.

For odd $m$, the rank-$m+1$ symmetric power sheaf has local invariant dimensions $1,1,0,0$: the two unipotent cusps have a single Jordan block; the additive monodromies of orders six and two have no fixed vector in odd weight. The $-I$ at 5 also implies no global invariants; by duality $H^2$ is zero. The Grothendieck–Ogg–Shafarevich Euler characteristic gives

$$\dim H^1(\mathbb P^1_{\overline{\mathbb Q}},j_{U,*}\mathrm{Sym}^m\mathcal V)=2m.$$

This parabolic cohomology is pure of weight $m+1$. For $m=7$ call the untwisted representation $M_7$, of dimension 14. A genuine compatible algebraic half-trace family on the marked cover $s^2=t$, traced to $\mathbb Q(t)$ and spread to a smaller open subset if necessary, has projected geometric cohomology class in $H^1(U',\mathrm{Sym}^7\mathcal V)(4)$. Indeed the fibre projector leaves only cohomological degree seven, so the Leray edge in total degree eight is the required component. The boundary quotient of this open cohomology has weights greater than eight before twisting (local invariant/coinvariant description, or the standard mixed-weight sequence); a cycle class of weight eight belongs to the parabolic part. For example the cuspidal boundary is the coinvariant of the unipotent monodromy with the boundary Tate twist, of weight $2m+2$, and an omitted smooth fibre has weight $m+2$. There are no additive boundary invariants in odd weight. The same geometric Hodge argument works over $\mathbb C$.

Thus a family with nonzero rational generic projected AJ class necessarily produces a rational Tate direction in $M_7(4)$. The generic class is detected geometrically: the Hochschild–Serre kernel is zero because the geometric monodromy contains $-I$, also modulo odd $\ell$. To use a special fibre to prove generic nonvanishing, one still needs a spread of the integral projector and cycle, compatibility of specialization, and no residual invariants. In the good family over the open subset, a zero generic integral class implies zero restrictions, using injection of unramified classes into generic cohomology. This gate only concerns a single spreadable family; an ad hoc choice of cycles at separate endpoints need not satisfy it.

### 6.2 Exact finite-field computation at 7

For $q=7^d$ and $t$ in the good locus, put $a_t=q+1-\#R_t(\mathbb F_q)$. The symmetric seventh trace is $h_7(a_t,q)$ where $h_0=1$, $h_1=a_t$ and $h_i=a_th_{i-1}-qh_{i-2}$. The local traces at the additive points are zero. The nodal point at 0 is nonsplit over $\mathbb F_7$ (tangent squareclass 405), so contributes $(-1)^d$, and infinity is split and contributes 1. The trace formula gives

$$\operatorname{Tr}(F_7^d\mid M_7)=-\sum_{t\,\mathrm{good}}h_7(a_t,7^d)-(-1)^d-1.$$

The computation uses good tame reduction at 7 and the base-change description of middle-extension cohomology; choose an auxiliary coefficient prime distinct from 7 and 3. The result is independent of this choice by the trace formula. Point counts are exact: the C++ program constructs finite fields by explicit irreducible polynomials (a full multiplicative generator table also verifies the field), groups parameters into Frobenius orbits, then searches the Hasse interval for group orders annihilating an elliptic point by baby-step giant-step. The actual order is necessarily in the intersection of all candidate lists. If one candidate remains it is proved exact; otherwise the program falls back to the full character sum. It checks against full character sums at $q\le343$. No probabilistic order estimate is used. All seven traces replay in about 25 seconds on the development container.

| $d$ | $\mathrm{Tr}(F_7^d)$ |
|---:|:---|
| 1 | -1134 |
| 2 | 12865538 |
| 3 | -12936931686 |
| 4 | -11827657419634 |
| 5 | -95768780445897174 |
| 6 | -426896036080606095934 |
| 7 | -10268846422607385240894 |

Newton identities give the first eight descending coefficients (including leading 1):

$$1,1134,-5789791,-2739403800,24470107541229,$$

$$19454443790908518,23136488271521086861,0.$$

The parabolic Poincaré pairing has weight eight and is symmetric (cup product sign times the odd symmetric power's alternating polarization). Therefore the remaining coefficients obey $c_{14-i}=\epsilon 7^{4(14-2i)}c_i$, where $\epsilon=\pm1$. Since the middle coefficient vanishes, the first seven traces alone do not fix the sign. Both candidates satisfy the Weil absolute-value bounds; using either arbitrarily would be a serious error.

### 6.3 Resolving the determinant sign without an eighth full count

The rational 3-isogeny kernel has nonzero points with

$$x=3(t-5)(t+27),\qquad y^2=11664(t-5)^3(t+27).$$

Substitution into the 3-division polynomial verifies the assertion identically (see `verify_symbolic.py`). Over $q=7^8$, the action on the kernel line of $R_t[3]$ is $\lambda=\chi((t-5)(t+27))$. The determinant is $q=1\bmod3$, so $a_t\equiv2\lambda\bmod3$. The symmetric-power trace recurrence gives $h_7\equiv a_t\bmod3$ for $a_t=\pm1$. The quadratic character sum of the product of two distinct monic linear factors over $\mathbb F_q$ is $-1$; excluding $t=0$ removes a contribution $+1$, while the additive points contribute zero. The good sum of $\lambda$ is $-2$. Both cusps contribute $+1$ in the eighth power. Hence

$$\operatorname{Tr}(F_7^8\mid M_7)\equiv-(2(-2)+2)\equiv2\pmod3.$$

Newton identities predict residue 1 for $\epsilon=+1$ and residue 2 for $\epsilon=-1$. Therefore $\epsilon=-1$. Exact division gives

$$P_7(X)=(X-2401)(X+2401)Q_{12}(X),$$

where $Q_{12}(\pm2401)\ne0$. The full coefficient list is in `upgrade_results.json`. The optional symbolic script additionally checks that the normalized degree-12 factor $2401^{-12}Q_{12}(2401X)$ has no cyclotomic factor. The search is exhaustive: a cyclotomic factor of degree at most 12 has $\varphi(n)\le12$, which implies $n\le288$ since $\varphi(n)^2/n\ge1/2$. Thus the only normalized roots of unity are $+1,-1$, each simple. This excludes any additional Tate directions after any finite constant-field extension, by considering a good place over 7. Over $\mathbb Q$ the dimension bound is one. Over a number field with a place of odd residue degree at 7 the same bound one holds; over arbitrary constant extensions the bound is two.

**Interpretation.** This does not prove a rational Tate class exists. A single Frobenius eigenspace is not a global invariant. It only identifies a unique available rational direction and a two-dimensional potential Tate space, making the search substantially more targeted. A second good-prime polynomial with no $p^4$ eigenvalue would rule out the rational compatible half-trace family. A comparison of potential Tate characters across primes could also constrain the quadratic constant-field route. If a global invariant exists, proving it algebraic and producing a cycle with nonzero integral specialization are additional steps.

### 6.4 Tentative Hodge refinement (not relied upon)

An invariant Higgs-complex calculation suggests the Hodge numbers of $M_7$ are $(2,2,1,1,2,1,1,2,2)$, ordered by $h^{p,8-p}$ for $p=0,\dots,8$. The interior graded maps have length-one cokernel at the quadratic additive point $t=5$; at the order-six point $-27$, the extra length is one when $2p-7\equiv1\bmod6$, from the local character shifts and period-map ramification. There are no extra zeros at the orbifold branch points $j=0,1728$ after accounting for the local uniformizers. Hodge symmetry and dimension 14 then give the two endpoint dimensions. This is a provisional calculation of the filtered intersection-cohomology lattice; the conventions at the additive points deserve independent verification. None of the Tate bounds uses these Hodge numbers.

## 7. Analytic upgrade for 176c2

Use the unnormalized motivic convention (weight seven, center $s=4$). The curve has minimal discriminant $-2^8 11^3$, $c_4=2^7\cdot29$, conductor 176, split multiplicative reduction at 11, and potentially good reduction at 2 ($v_2(j)=13$). The valuation of the discriminant forces the tame factor 3 in the potentially good inertia order, while conductor exponent 4 forces nontrivial wild inertia. The possible inertia images are $C_6$ and $\mathrm{SL}_2(\mathbb F_3)$. This uses the standard classification of potentially good inertia at 2. Every nontrivial higher ramification subgroup is a finite 2-group in $\mathrm{SL}_2$ and contains $-I$; hence in every odd symmetric power it has no invariants. Inertia itself also contains $-I$. Therefore the Artin conductor at 2 is four times that for the elliptic curve at weight seven, namely 16; the local Euler factor is 1. At 11 the special representation has a single invariant line under monodromy, so the conductor exponent is seven and the local Euler factor is $(1-11^{-s})^{-1}$.

The cyclic and nonabelian inertia root-number formulas in Dummigan–Martin–Watkins, §§5–6 and 10.1, give $W_2=+1$ in both possibilities for weight seven. In the cyclic case at 2 the conductor of the order-six inducing character and its cube agree; the root sign formula at $m\equiv7\bmod12$ is then +1. In the $\mathrm{SL}_2(\mathbb F_3)$ case the weight $7\bmod8$ formula is +1. The split multiplicative place has sign $-1$ in odd weight, while the archimedean sign is $i^{8+6+4+2}=+1$. Thus

$$N(\mathrm{Sym}^7 E)=2^{16}11^7=1277111238656,\qquad W=-1.$$

By Newton–Thorne symmetric-power automorphy and the functional equation (non-CM elliptic curve), the central value vanishes and the analytic order of vanishing is positive and odd. This is a derivation from published formulas, not a claim of novelty, a numerical derivative computation, or a proof of the Bloch–Kato rank prediction. The conductor and local factors should be cross-checked in independent analytic software before calculating a leading term. The odd sign makes this a motivated choice of curve for a single rational seed. It does not imply that a compatible family exists over the precise root base of Section 6.

## 8. Literature audit and research priorities

See `LITERATURE.md` for individual sources, scope and explicit non-priority claims. The literature audit was targeted, not exhaustive. There are many nontrivial higher-codimensional Griffiths cycles, including cycles involving CM and Kuga–Sato varieties, and substantial general results in automorphic motives. The specific missing construction here is a rational primitive weight-seven cycle on a non-CM fixed elliptic self-power, preferably in the compatible modular family. No checked reference supplied this precise input; that is a statement about the search, not a theorem of nonexistence or first priority.

The following research order is recommended:

1. **Cohomology before geometry.** Verify the parabolic calculation independently (including the dimension and good reduction of the middle extension). Compute a second good-prime polynomial or use a compatible mod-$\ell'$ sheaf calculation to test for a rational Tate line. The single-prime result already shows that searching a large space of unrelated parity cycles cannot create more than one rational generic cohomological direction on this base.
2. **Separate the isolated seed from the family.** Positive odd analytic rank supplies independent motivation. Search for an isolated cycle first at 43 or 71, using the torsion-free degree thresholds. An isolated seed can be valuable even if the modular-family gate fails. The finite-field calibration cycle is not liftable by lifting its Frobenius divisors individually.
3. **Avoid the uniform parity obstruction.** Look for nonstandard covers, ramified Pryms, or a family of degree-seven divisors not parameterized by a linear system, with an actual character of support at most seven. Check the character and the level before calculating intersections. Ordinary symmetric products and products of low-dimensional cycles are insufficient for the primitive AJ target.
4. **If a Tate direction survives, identify it.** Compare normalized Frobenius polynomials at several primes, examine the monodromy of the associated variation, and compute the rational Hodge subspace/period relations. A Tate line is necessary, not sufficient: algebraicity and integral nonvanishing are still required. If the gate rules out a family over $\mathbb Q(t)$, investigate a different twist or nontrivial cover and rederive the tower fields; one cannot simply reuse the signed-permutation conclusion unchanged.
5. **Only then amplify.** Verify the geometric specialization and the weight-independent Kummer hypotheses, use the period-one detector for all depths, and apply single-layer optimal fields. The newly available period-two/three detectors are useful independent cross-checks and possible fallback routes.

The most useful positive new theorem is the uniform Prym obstruction together with the explicit Tate-direction gate. The strongest remaining opportunity is not another larger modular Prym, but a genuine construction of the unique possible rational generic Tate direction, or a proof that it cannot exist and a redesigned base.
