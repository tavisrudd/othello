# Astra (ChatGPT) input, 2026-12-07

Tavis relayed this from a ChatGPT Astra session that has read all the sym5
papers. The supervisor wrote this digest; inline symbols were lost in the
copy and are reconstructed where the meaning is unambiguous. These are
suggestions, not results, except where marked "checked by Astra".

## Literature correction
Shnidman-Sweeting 2612.00336 Thm 13.2 proves infinite-dimensionality under
three arithmetic hypotheses on rational Legendre parameters; Remark 13.6
shows these hold for a density-one set of such parameters. Not every
Legendre parameter, and not density one on the rational j-line. A cofinite
j-invariant theorem for E^3 would be substantive and new (Astra found no
prior cofinite result; not exhaustive).

## 1. Cleaner routes to infinite-dimensionality on E^3
A. Fixed-degree Cadoret. For fixed N, pull the family back along the modular
correspondence of cyclic N-isogenies and transport the cycle to the source
curve. If the transported classes are generically independent, Cadoret
gives independence after specialization outside a finite set depending on
N. Result: for every R, all but finitely many rational j have Griffiths rank
>= R. Weaker than cofinite infinite-dimensionality (union of exceptional
sets over R may be infinite) but needs no periodic finite-field
nonvanishing. Good intermediate theorem; tests the generic-independence
mechanism separately from arithmetic recurrence.
B. Fixed sibling-comparison cover. Replace the sibling-sign (quadratic
character) condition by independent Abel-Jacobi classes b_1, b_2 in
H^1(B, V_l) on a finite cover B where two terminal branches are transported
to the same Sym^3 local system (quadratic transport twists trivialized). Use
Cadoret's residual theorem (2.6.2.2, mod-l classes of bounded rank), not only
Cor 4.4.2. If the specialized linear image contains SL_2, independence forces
the joint translation group V_l + V_l (irreducibility, inflation-restriction,
Sah). Chebotarev then gives primes with loc(b_1) != 0, loc(b_2) = 0: a
character-free amplification criterion. Removes genus-0 obstructions from
quadratic descent characters. Remaining task: generic independence; the
isolated twist ramification at t = 4 looks useful.

## 2. Consider an odd-degree tower instead of 2-isogenies
The S4-quartic elliptic curve is the quadratic twist of the Legendre curve by
d(t) = 4 - t. At t = 4 the Legendre curve is nonsingular with j = 35152/9
(non-CM, not integral): the same isolated twist-ramification phenomenon as
the Sym^5 sibling characters. An odd-degree isogeny transports the full
level-2 (Legendre) marking canonically (isomorphism on 2-torsion), so 3-,
5-, ... isogeny towers work. For ordinary curves with distinct split
Frobenius eigenvalues mod the isogeny prime, horizontal isogenies form a
periodic marked correspondence. Start with degree 3: the Sym^5 tower
machinery should transfer nearly verbatim (rank 4 vs 6; amplification degree
3; quadratic transport character; torsion bound 4). If low-genus exceptional
curves appear, use a large fixed isogeny prime as a second free parameter
(alongside a large regulator prime). Not yet a theorem: periodicity with the
transported marking, joint comparison monodromy, Chebotarev compatibility.

## 3. Finite-field recurrence for the 2-isogeny route (checked by Astra)
SS recurrence t' = 4s/(s+1)^2, s^2 = t; twist parameter 4 - t; SS identity
Nm(4 - t') = t^2 + t + 1 mod K^x2. For p = 3 mod 4 (reconstructed: the
argument needs -1 a nonsquare), let S_p = {t in F_p : t, 1-t nonzero
squares}. Each t in S_p has a unique square square root s; f(t) =
4s/(s+1)^2 is a square and 1 - f(t) = ((s-1)/(s+1))^2, so f maps S_p to
itself; t and 1/t cannot both lie in S_p (1 - 1/t = -(1-t)/t nonsquare), so
f is injective, a permutation of S_p: every element lies on a periodic
rational 2-isogeny path. Terminal parameters u and u/(u-1); twist product
(4-u)(3u-4)/(u-1); since u-1 is a nonsquare on S_p (reconstructed), the
terminal twist distinction is ((4-u)(3u-4) / p) = 1 when neither factor
vanishes. Cheap screening for good-reduction 2-isogeny certificates without
the return period. Limitation: p = 3 mod 4 may be incompatible with
degree-one primes of the Legendre parameter field if it contains sqrt(-1):
expect genus-0 obstruction families to the chosen certificate (not to
infinite-dimensionality).

## 4. What the torsor method adds beyond Cadoret/Northcott
Prescribed arithmetic detection: nonvanishing at a specified coefficient
prime; prescribed local AJ values; simultaneous nonvanishing with auxiliary
Frobenius conditions; exact detection densities from the affine image;
irreducible Galois representations of growing rank; infinite Chow mod l
(with coniveau input); possibly effective exceptions. Joint-detection
formula: independent residual classes b_1..b_r in absolutely irreducible V
with H^1(G,V) = 0 have joint translation group V^r; conditional on Frobenius
in the class of g, local classes are jointly uniform on the r-fold
coinvariant space; with d(g) = dim V/(g-1)V, the proportion with exactly s
specified classes nonzero and r-s zero is (1 - l^{-d(g)})^s l^{-d(g)(r-s)}.
Limitation: unbounded-degree nonvanishing cannot come from gonality alone
(every finite étale torsor trivializes over a finite extension).

## 5. Chow mod l: start from Schoen's seeds
Schoen 2000 Thm 0.1: CH^2(E^3)/l infinite for transcendental j, l in
{5,7,11,13,17}. Prop 3.1 constructs arithmetic seeds at all five l (as
quoted: (l, detector prime) = (5,13), (7,29), (11,41), (13,43), (17,73);
quartic parameters lost in the copy, see Schoen/BST Table 9.2), with
irreducibility of the residual Sym^3, ordinary reduction, and nonvanishing of
the projected AJ class. Use these as the initial test cases; no new twisted
seed at 5 needed. Caution: nonzero AJ mod l over a number field does not by
itself give nondivisibility in CH over Qbar; that needs Schoen's coniveau /
Bloch-Esnault step.

## 6. Explicit coefficient prime for sym5-griffiths-exceptional via the integral Betti cocycle
Let eta in H^1(U(C), T_Z) be the integral class with cocycle c; generators
gamma_i, M_i = rho(gamma_i), c_i = c(gamma_i). At the isolated twist point
(gamma_5) M_5 = -I. For odd l, eta mod l = 0 iff some v has c_i = (M_i - I)v
for all i; the gamma_5 equation forces v = -c_5/2. Put
D_i = 2c_i + (M_i - I)c_5. Then eta mod l = 0 iff D_i = 0 mod l for all i.
With m the gcd of all coordinates of all D_i in an integral basis, apart from
primes excluded by denominators and the realization comparison,
P_eta = {l : l | m}. One nonzero coordinate certifies every admissible l not
dividing it. Algorithm: integral basis of the Sym^5 local system; bounding
chain for the projected Fano cycle; transport around generators; express
differences; compute D_i and their content. Harder to implement than a new
finite-field certificate (lower risk short term), but determines all of
P_eta.

## 7. ELS Cor 4.6 discrepancy (checked by Astra, independently of us)
K = Q(zeta_7)^+, alpha = zeta_7 + zeta_7^{-1}, L = (-1+alpha+alpha^2)x +
(1+alpha)y + (-1-alpha^2)z, C : L^4 + (L^sigma)^4 + (L^sigma^2)^4 = 0. Both
5 and 11 inert; determinant of the conjugate forms -21; over F_{p^3} C is the
Fermat quartic. #C(F_125) = 192, #J(F_5) = 148 = 2^2·37; #C(F_1331) = 1332,
#J(F_11) = 1332 = 2^2·3^2·37 (P_p(T) = 1 - aT^3 + p^3T^6, a = (p^3+1-#C)/3).
So 2368 = 2^6·37 is impossible for the printed model and primes. Astra
suggests telling the authors privately (Tavis's call). Pure-Python
reproduction code in Astra's message (not committed here).

## 8. Literature to add
Nori, "Cycles on the generic abelian threefold" (1989), pp. 191-196
(modular-correspondence amplification). Zelinsky, "Some abelian threefolds
with nontrivial Griffiths group", Compositio Math. 78 (1991) 315-355
(explicit genus-3 curves on products of three elliptic curves; relevant to
Ciani). Buhler-Schoen-Top 1997 supplies Schoen's seeds.

## 9. Other families
Ciani quartics (J ~ E1 x E2 x E3, rank-8 tensor motive; ELS shadows and
Zelinsky; choose a one-parameter subfamily with independent variation).
Gross-Schoen modified diagonals (with the semistable detector; needs
correspondences on a fixed target). Bielliptic Picard curves: controls only
(Laga-Shnidman: Ceresa class = point Q_t on an elliptic curve; torsion mod
algebraic equivalence for Picard curves); use their automorphism vanishing
criteria as a cheap screen. Primitive higher Chow classes on abelian
surfaces: independent application.

## 10. Method framing and a warning
Generic independence -> prescribed simultaneous local behaviour -> global
consequences (Cadoret specializes independence; affine monodromy gives
independent translations; Chebotarev gives local observations; correspondences
amplify; gonality controls exceptions). Quadratic characters become one
option, not essential. Warning: distinguishing quadratic characters over a
terminal path field does not automatically distinguish their restrictions
after adjoining the whole division field; Nori's successive norm argument and
the full affine translation argument avoid this in different ways.

Astra's suggested priorities: E^3 rational Griffiths: odd-degree Hecke tower
and finite sibling-comparison torsor; E^3 Chow mod l: Schoen's five seeds;
Sym^5 explicit prime: integral Betti cocycle; Sym^5 explicit exceptions:
continue the modular-image classification; ELS: tell the authors; next
motive: Ciani quartics.
