# C1382 phase 1: Chebotarev propagation of the certificate (47, 40) and the relative sieve

Worker: claude-c1382, 2026-12-06. Paper: sym5-griffiths-density at v0.5.0 (read only).
Input: notes/C1382/astra-review-v050.md (Astra's proposal, treated as a claim to verify).
Named-expert routing: no entry of notes/2026-07-07-named-expert-personas-context.md covers
papers/sym5-griffiths-density/, so no dossier was loaded.

Paper labels are cited as `lem:...`, `prop:...`, `thm:...`. New statements proved here are
numbered N1, N2, ... Evidence bundle: notes/C1382/c1382_checks.py, c1382_checks.json,
c1382_replay.gp, c1382_replay.txt, SHA256SUMS (section 7).

## 0. Summary

1. Lift. Take t0 = -1323 = -3·21². Then t0 ≡ 40 (mod 47), and since
   J_3(t) - 1728 = (t²+18t-27)²/t (verified), t ∈ -3·Q^{×2} makes (1728 - J_3(t))/3 a rational
   square: J_3(t0) = 1728 - 3·v0² with v0 = (t0²+18t0-27)/63 = 191832/7. So the curve R_{t0}
   itself lies in the family j = 1728 - 3v², and the two residues v ≡ ±v0 serve every
   propagated prime without enlarging the comparison field. The class -3·Q^{×2} is a
   convenience, not a requirement: any rational lift of 40 works after adjoining
   √(-3t0) (N6 below).
2. Comparison field M_47 = Q_b · Q(R[2]) · Q(R[3]) · Q(R[7]) · Q(i) · M', where R = R_{t0},
   b = cl(X_{t0}) mod 7, M' = Q(√(5J(J-J_1(5)))) · (normal closure of Q(y0, √(δ(t0)δ(y0)))),
   J = J_1(t0), and y0 is the second 47-adic root of Q_J. Unramified at 47. φ is its Frobenius
   at 47 (fixed embedding ι_47).
3. N3 (propagation): outside a finite set S, every prime q with Frobenius class C_φ in
   Gal(M_47/Q) gives a certificate (q, t0 mod q), with conjugate markings. These primes have
   natural density |C_φ|/[M_47:Q] > 0.
4. N5 (density one on the v-line): for a set of v ∈ Q of natural density one (ordered by
   height), every elliptic curve over a number field with j = 1728 - 3v² and without complex
   multiplication has ΠGriff³(E⁵) infinite-dimensional over Q̄ and C. The only CM members of
   the family are v = 0, ±24, ±2024, and v = 0, ±24 are not in the set.
5. N6/N7 (relative amplification): for any certificate with a Chebotarev propagation
   (N3, or the paper's prop:chebotarev), a rational lift t0, and f ∈ Q(v) nonconstant such that
   f(v) = J_3(t0) has a root in Q_p, the same density-one conclusion holds for j = f(v).
   Simplicity of the root is not needed. A residue-level sufficient condition (a simple root
   of f̄(v) = J_3(w̄) in F_p) makes the condition independent of the lift. Corollary N8: the
   family j = 1728 - d·v² has the density-one property whenever (-d/23) = 1 or (-d/47) = -1.

No step needs a decision before phase 2. Astra's proposal is correct in substance; section 6
lists the deviations, none of which changes the theorem.

## 1. The global lift and the square class

Identity (checked as a polynomial identity in the bundle, two programs):

    t·(J_3(t) - 1728) = (t+27)(t+3)³ - 1728t = (t² + 18t - 27)².

Hence for v ∈ Q and t ∈ Q^× with t² + 18t - 27 ≠ 0:

    J_3(t) = 1728 - 3v²  ⇔  v² = -(t²+18t-27)²/(3t)  ⇒  -3t ∈ Q^{×2}.

Conversely, for t = -3c² (c ∈ Q^×) the value (1728 - J_3(t))/3 = ((t²+18t-27)/(3c))² is a
square, so v(c) = (t²+18t-27)/(3c) = 3c³ - 18c - 9/c gives J_3(-3c²) = 1728 - 3v(c)². (The
double cover v² = (1728 - J_3(t))/3 of the t-line is branched only at t = 0, ∞, hence rational,
parametrized by c.)

Choice. 47 ≡ 2 (mod 3), so -3 is a non-square mod 47, and 40 is a non-square mod 47
(prop:certificate-47, all six cycle residues are non-squares), so 40/(-3) ≡ 18 is a square;
18 ≡ 21² (mod 47). Put

    c = 21,   t0 = -3·21² = -1323 ≡ 40 (mod 47),   v0 = 191832/7,
    j0 := J_3(t0) = -2^13·3^4·5^3·11^3 / 7^2 = 1728 - 3·v0²,
    J := J_1(t0) = -82944000/117649 = -2^13·3^4·5^3 / 7^6.

j0 is not integral, so R_{t0} has no complex multiplication. The model R_{t0} has
discriminant -2^8·3^12·(t0-5)^6·t0·(t0+27)^2 = ±2^40·3^23·7^2·83^6, and PARI's minimal
model has bad primes exactly {2, 3, 7, 83} (conductor 187491024). v0 mod 47 = 17, one of the
twelve classes of thm:explicit(3).

Consequences of t0 ∈ -3·Q^{×2}:
- Q(√t0) = Q(√-3) ⊂ Q(R[3]); the markings ±s = ±21√-3 of t0 live in k = Q(√-3).
- At every prime q ≡ 2 (mod 3), q ∤ 3·7, t0 mod q = -3·21² is a non-square: the markings are
  conjugate, as at 47.
- No field needs adjoining for the v-line: ±v0 are rational.

## 2. The comparison field and the propagation proposition

### 2.1 Frobenius criterion for an arbitrary curve (N1)

**N1 (lem:frobenius-criterion, general form).** Let R/Q be an elliptic curve, A = T_R/7T_R,
b ∈ H^1(Q, A), and Q_b the fixed field of the kernel of the homomorphism b|_{G_{Q(A)}}.
Then Q_b/Q is finite Galois and contains Q(A). For a prime p ≠ 7 unramified in Q_b with
Frobenius φ_p ∈ Gal(Q_b/Q), loc_p b is unramified and loc_p b ≠ 0 iff
b(φ_p) ∉ (φ_p - 1)A, a condition on the conjugacy class of φ_p. If R has good reduction at a
prime p0 ≠ 7 and loc_{p0} b is inflated from F_{p0}, then Q_b is unramified at p0.

*Proof.* The proof of lem:frobenius-criterion uses nothing about E_0 except: A is a finite
G_Q-module, b is a continuous cocycle, and (for the last assertion) at p0 the module A is
unramified and loc_{p0} b is inflated. Here A is unramified at p0 by Néron–Ogg–Shafarevich
(good reduction, p0 ≠ 7), so inertia I_{p0} ⊂ G_{Q(A)}, and b restricted to I_{p0} is the
restriction of an inflated class, hence zero; so I_{p0} lies in the kernel cutting out Q_b. ∎

Apply it to R = R_{t0}, b = cl(X_{t0}) mod 7. X_{t0} is the half trace over the marking
algebra Q[s]/(s² - t0), defined over Q, once t0 is admissible over Q. By thm:cert47(1)
the residue 40 is good at 47, so lem:return (K = Q, v = 47, t = t0; conjugate case) gives:
t0 is admissible, R_{t0} has good reduction R_40 at 47, and

    loc_47 cl(X_{t0}) = inf cl(X̄_40)  in H^1(Q_47, T_{R_{t0}}).

Reducing mod 7 (reduction commutes with inflation and with localization):
loc_47 b = inf(cl(X̄_40) mod 7), which is nonzero by thm:cert47(2) and injectivity of
inflation on H^1. So Q_b is unramified at 47 (N1) and b(φ_47) ∉ (φ_47 - 1)A.

Frobenius data at 47 (consistency, bundle): on R_40, X² - 6X + 47, ≡ X² - 1 (mod 3),
≡ (X-1)(X-5) (mod 7), and the cubic of R_40 has exactly one root in F_47 (so Frobenius on
R[2] is a transposition). On A = Sym⁵T_7(R)(-2)/7 the eigenvalues are 5^{i-2}, i = 0..5,
equal to 1 only for i = 2, so H^1(F_47, A) is a line. (At 23 it is a plane.)

### 2.2 Spread of the good residue to inert primes (N2)

**N2 (lem:spread for t0).** There is a finite set S_0 of primes such that for every prime
q ∉ S_0, the residue t0 mod q is a good residue at q. For q ≡ 2 (mod 3) its markings are
conjugate.

*Proof.* The proof of lem:spread, with k = Q(√-3), w replaced by t0, the markings ±s = ±21√-3,
and the prime of k above 47 (inert, residue field F_{47²} = k_{40}) in place of the prime above
23. The listed quantities (t0(t0+27)(t0-5), s-1, t0+3, θ, μ, θ³+3θ²-27θ-54, discriminant and
constant term of Φ_s) are elements of k whose reductions at the prime over 47 are the
corresponding quantities for ±s̄, s̄² = 40, which are nonzero because 40 is good
(thm:cert47(1)). So they are nonzero and units outside finitely many primes of k. The
generic fibre is smooth and the incidence open meets it because t0 is admissible (2.1).
Singular locus, relative Fano scheme (Altman–Kleiman) and the incidence open over the ring
of S-integers of k are handled as in lem:spread and lem:integral-model; the image of the
incidence open in Spec is open and contains the generic point, hence cofinite.
The argument never uses the degree of the residue field of the prime 𝔮 of k: for q inert in
k, κ(𝔮) = F_{q²} = F_q(s̄) = k_{t̄0}, and the fibre conditions at 𝔮 are exactly those of
def:good-residue for the conjugate markings ±s̄ ∈ F_{q²}; for q split they are those for
rational markings. Both markings ±s are treated separately (finitely many bad primes for
each). ∎

Remark (deviation from the 23 template). After C1379 the definition of good residue allows
either marking type, so N2 needs no hypothesis on the square class of t0 mod q. The same holds
for lem:spread: its restriction to primes at which -11 is a square, and the factor
Q(√-11) of the paper's M, are no longer needed for the certificate property. They are
harmless; whether to simplify prop:chebotarev is a phase-2 editorial choice. The square class
matters only for which curves a certificate reaches (rem:square-class).

### 2.3 The field M_47 and the Frobenius φ

Let E' = E_{t0} (j = J), 3-isogenous to R_{t0} over Q by φ_{t0}, good reduction at 47 with
trace a_47 = 6 (R_40 has 42 points). By lem:local-tower (trace 6 satisfies (T): 3 | 6, 6 ≠ 0,
47 ≡ 3 mod 4), Q_J has exactly two roots in Q_47 under ι_47. One is t0 (J_1(t0) = J). Let
y0 ∈ Q̄ be the other (ι_47(y0) ∈ Q_47); its residue is 46 = 729/23 (bundle; 23 is the
predecessor of 40, prop:certificate-47). Put u = 729/y0, so J_3(u) = J_1(y0) = J and
g_u = Q_J/(X - y0) has the root t0. Define

    M' = Q(√(5J(J - J_1(5)))) · Ñ,   Ñ = normal closure of Q(y0, √(δ(t0)δ(y0))),
    M_47 = Q_b · Q(R_{t0}[2]) · Q(R_{t0}[3]) · Q(R_{t0}[7]) · Q(√-1) · M'.

M_47 is finite Galois over Q and unramified at 47:
- Q_b: N1 and 2.1.
- Division fields: good reduction at 47, 47 ∉ {2, 3, 7}.
- Q(√-1): 47 odd.
- M': Q_J is monic with 47-integral coefficients (J has denominator 7^6) and unit discriminant
  -3^39 J²(J-1728)² since J ≡ 12, 1728 ≡ 36 (mod 47); 5J(J - J_1(5)) is a 47-adic unit since
  J ≡ 12 ≢ 0, J_1(5) ≡ 24 (mod 47); δ(t0)δ(y0) is a unit with residue δ(40)δ(46) ≠ 0
  (proof of prop:sibling-sign: δ has nonzero residue at the roots of Q̄_J when
  J̄ ∉ {0, 1728, J_1(5)}).

Let φ ∈ Gal(M_47/Q) be the Frobenius at the prime induced by ι_47. Its known restrictions:
nontrivial on Q(√-3) ⊂ Q(R[3]) and on Q(√-1); on R[ℓ] (ℓ = 2, 3, 7) it acts as Frobenius
of R_40 over F_47; it fixes √(5J(J-J_1(5))) (Legendre symbol +1 at 47) and moves
√(δ(t0)δ(y0)) (Legendre symbol -1), so the sibling sign at 47 is ς_47 = (+1)(-1) = -1, in
agreement with condition (5) of prop:certificate-47 (siblings 8 ± 2i, a_{47²} = 58 =
-(a² - 2·47)), via prop:sibling-sign (applicable: 47 ≥ 7, J̄ = 12 ∉ {0, 36, 24}).

### 2.4 The propagation proposition (N3)

**N3.** Let S be the union of S_0 (N2), the primes 2, 3, 5, 7, 83 (bad primes of R_{t0} and
the small primes), the primes ramified in M_47, and the primes dividing the numerator of
J - J_1(5) (namely 2, 11, 83, 499, 1399). For every prime q ∉ S whose Frobenius class in
Gal(M_47/Q) is C_φ, the pair (q, t0 mod q) is a certificate, with conjugate markings. These
primes, P_47, have natural density |C_φ|/[M_47:Q] > 0.

*Proof.* Choose a prime 𝔓 of M_47 over q with Frobenius φ and ι_q inducing it. M_47 is
unramified at q and at 47, so the elements of M_47 fixed by φ are exactly those with
ι_q-image in Q_q, and also those with ι_47-image in Q_47. Write t̄ = t0 mod q (q ∤ 3·7, so t0
is a q-adic unit).

(1) φ is nontrivial on Q(ζ_3) ⊂ Q(R[3]), so q ≡ 2 (mod 3); q ≥ 11 and q ≠ 7 as q ∉ S.

(2) N2: t̄ is a good residue (q ∉ S_0), with conjugate markings since q ≡ 2 (mod 3).

(3) R_{t0} has good reduction R_{t̄} at q (q ∤ 2·3·7·83, and t̄(t̄+27)(t̄-5) ≠ 0 by (2)).
Frobenius at q on R[2], R[3], R[7] is conjugate to Frobenius at 47, characteristic polynomial
X² - 6X + 47. So a_q ≡ 6 (mod 3·7) and a_q ≡ 0 (mod 2): 3 | a_q, a_q ≡ 6 (mod 7) so a_q ≠ 0.
For the j = 1728 clause of (T) the trace is even, so the parity argument is unavailable; but
φ is nontrivial on Q(√-1), so q ≡ 3 (mod 4), and then every curve over F_q with j = 1728 has
trace 0 ≠ a_q (machinery.tex, after the definition of (T)). So (T) holds.

(4) N1 at 47 and at q, whose Frobenius classes in Gal(Q_b/Q) agree (both restrict C_φ):
loc_q b ≠ 0, hence loc_q cl(X_{t0}) ≠ 0. lem:return at q (K = Q, v = q, t = t0, t̄ good by (2),
q ≥ 5, q ≠ 7; conjugate case) gives loc_q cl(X_{t0}) = inf cl(X̄_{t̄}), so cl(X̄_{t̄}) ≠ 0.

(5) E' = E_{t0} has good reduction at q (isogenous to R_{t0}) and trace a_q, which satisfies
(T) by (3). lem:local-tower: Q_J has exactly two roots in Q_q and J̄ ∉ {0, 1728}. t0 is one;
y0 is fixed by φ (because ι_47(y0) ∈ Q_47), so ι_q(y0) ∈ Q_q is the other, and t0 ≠ y0 (their
residues at 47 differ). Let ū = 729/ȳ0. Then J_3(ū) = J_1(ȳ0) = J̄ (Fricke), and Q̄_J has
exactly the two F_q-roots ȳ0 = 729/ū and t̄, so ū ∈ T_q and f(ū) = t̄. prop:tower-at-p
applies to t̄ (condition (3)), so t̄ lies on a cycle of f; by injectivity of f, ū is its
predecessor, and the siblings are the two roots of ḡ_ū = Q̄_J/(X - ȳ0) outside F_q. As
q ∉ S, J̄ ≠ J_1(5) mod q; prop:sibling-sign (q ≥ 7) for the reduction of E' with
{x1, x2} = {t̄, ȳ0} gives sibling trace ς_q·(a_q² - 2q) with

    ς_q = ( 5J(J - J_1(5)) / q ) · ( δ(t̄)δ(ȳ0) / q ).

The first factor is +1 iff φ fixes √(5J(J-J_1(5))). For the second, 𝔓 ∩ Q(y0) has residue
field F_q (φ fixes y0), and δ(t0)δ(y0) is a unit there with residue δ(t̄)δ(ȳ0) ≠ 0, so the
factor is +1 iff φ fixes √(δ(t0)δ(y0)). The same holds at 47 with the same φ, so
ς_q = ς_47 = -1. Since a_q² - 2q ≠ 0, a_{q²}(R_s) = -(a_q² - 2q) for the siblings s, which is
condition (5) (def:certificate: #R_s(F_{q²}) = q² + 1 + (a_q² - 2q)).

Density: Chebotarev's theorem (Serre, §2.1 Théorème 1), S finite. ∎

Transport table (q ∈ P_47).

| Condition of def:certificate | Field in M_47 carrying it        | Lemma used                                              | Status at q                              |
|------------------------------|----------------------------------|---------------------------------------------------------|------------------------------------------|
| (1) q ≡ 2 mod 3, q ≥ 5, ≠ 7  | Q(ζ_3) ⊂ Q(R[3]); S              | none                                                    | proved                                   |
| (2) good residue (conjugate) | none (spread); Q(√-3) for type   | N2 (lem:spread proof), lem:integral-model               | proved                                   |
| (3) 3 | a, a ≠ 0             | Q(R[3]), Q(R[7])                 | trace mod ℓ from Frobenius on R[ℓ]                      | proved                                   |
| (3) no j = 1728 of trace a   | Q(√-1) (a_q even)                | (T) discussion in machinery.tex                         | proved                                   |
| (4) cl(X̄_{t̄}) ≠ 0          | Q_b, b = cl(X_{t0}) mod 7        | N1, thm:cert47(2), lem:return (conjugate case)          | proved                                   |
| (5) cycle and predecessor    | Q(y0) ⊂ Ñ                        | lem:local-tower, prop:tower-at-p, lem:moduli            | proved                                   |
| (5) sibling sign ς = -1      | Q(√(5J(J-J_1(5)))), Ñ            | prop:sibling-sign (J̄ ≠ J_1(5): 12 ≠ 24 at 47; q ∉ S)   | proved                                   |
| v-line residues ±v0          | none (v0 ∈ Q)                    | identity of section 1                                   | proved                                   |

### 2.5 Per-prime theorem (N4)

**N4 (thm:per-prime for P_47).** Let q ∈ P_47, F a number field, w a place with F_w = Q_q, and
E/F without complex multiplication with j(E) w-integral and j(E) ≡ j0 (mod w). Then
ΠGriff³(E⁵_{Q̄})_Q and ΠGriff³(E⁵_C)_Q are infinite-dimensional, and so is ΠGriff³(E''⁵)
for every elliptic curve E'' over a number field with j(E'') = j(E).

*Proof.* The proof of thm:per-prime with w̄ replaced by t̄ = t0 mod q and j(E_0) by j0:
P(X) = (X+27)(X+3)³ - j(E)X reduces to a squarefree polynomial (j0 mod q ∉ {0, 1728} by
lem:local-tower) with the root t̄, Hensel gives t ∈ Q_q with J_3(t) = j(E) and residue t̄;
t̄ ≠ 5 (good residue); thm:certificate for (q, t̄) with K = F(t) and the place given by
t ∈ Q_q; R_t ≅ E over Q̄ (j ≠ 0, 1728); the last assertion of thm:certificate. ∎

## 3. The relative sieve on the v-line (N5)

**N5.** Let V ⊂ Q be the set of v such that for some q ∈ P_47, v is q-integral and
v ≡ ±v0 (mod q). Then V has natural density one in Q, ordered by height
H(g/h) = max(|g|, h). For every v ∈ V other than v = ±2024, every elliptic curve E over a
number field with j(E) = 1728 - 3v² has ΠGriff³(E⁵_{Q̄})_Q and ΠGriff³(E⁵_C)_Q
infinite-dimensional. The values v = 0, ±24 are not in V.

*Proof.* Residues. For q ∈ P_47, q ∤ 3·7 and v0 is q-integral with v0 ≢ 0 (mod q), since
3v0² = 1728 - j0 and j0 ≢ 1728 (mod q) by lem:local-tower. As q is odd, ±v̄0 are two distinct
residues, and they are exactly the solutions of 1728 - 3v² ≡ j0 (mod q) (3 invertible).
For q-integral v ≡ ±v0, j = 1728 - 3v² is q-integral with j ≡ j0 (mod q). (Bundle: brute-force
count of residues equals {±v̄0} at all six test primes.)

Property. Let v ∈ V, witnessed by q, and let E over a number field have
j(E) = 1728 - 3v² and no CM. Choose an elliptic curve E_Q over Q with the same j-invariant
(every rational j occurs over Q); it has no CM, as CM depends only on j. N4 with F = Q and
the place q applies to E_Q (j is q-integral and ≡ j0 mod q), and its last assertion gives the
property for E.

Density. P_47 has positive natural density, so by partial summation (as in the proof of
thm:density-one) Σ_{q ∈ P_47} 2/(q+1) = ∞. lem:sieve(2) is a statement about rational numbers
ordered by height and applies verbatim to v: for finite Q ⊂ P_47 and S_q = {±v̄0}, the v that are
q-integral with v mod q ∈ S_q for all q ∈ Q have density Π_{q∈Q} 2/(q+1). Inclusion–exclusion
over subsets of Q gives density 1 - Π_{q∈Q}(1 - 2/(q+1)) for the union over Q, which is
contained in V. So the lower density of V is at least 1 - exp(-Σ_{q∈Q} 2/(q+1)) for every
finite Q, hence one.

CM. The thirteen rational CM j-invariants are imported (Silverman, Advanced Topics, App. A).
1728 - 3v² is one of them for v ∈ Q exactly when v ∈ {0, ±24, ±2024} (j = 1728, 0,
-12288000), by checking whether (1728 - j)/3 is a rational square (bundle, Python and
PARI). For v = 0 and v = ±24, j ∈ {1728, 0} cannot be ≡ j0 (mod q), q ∈ P_47, by
lem:local-tower, so these v are not in V. v = ±2024 is excluded by hypothesis; the
reduction of a curve with CM by an order of Q(√-3) at q ≡ 2 (mod 3) is supersingular
(Deuring, imported, not needed), while R_{t̄0} is ordinary (a_q ≠ 0), so ±2024 ∉ V as well;
this is not used. ∎

Remarks.
- v with 47 in the denominator need no special treatment: they lie in V or not according to
  the other primes of P_47. thm:explicit(3) is the instance q = 47 with all twelve classes
  (two per cycle element); N5 uses two classes per q.
- At q ∈ P_47 one could use all cycle elements x ∈ Z(t̄0) \ {5}: every x has the same square
  class (rem:square-class), so 1728 - 3v² ≡ J_3(x) has two solutions for each, giving local
  density up to 2ν/(q+1). Not needed for density one; not claimed.
- The theorem is stated on the v-line. On the j-line the family j = 1728 - 3v² has density
  zero, which is why the v-line (with its own height) is the right ordering.

## 4. Relative amplification for j = f(v) (N6, N7, N8)

### 4.1 General propagation (N3') — scope of what is proved

The proof of N3 uses the specific seed only through: a certificate (p, w̄) with p ≥ 11; a
p-integral rational lift t0 of w̄; (G1) the trace a of R_{w̄} is odd or p ≡ 3 (mod 4);
(G2) J_1(w̄) ≠ J_1(5) in F_p. With a prime ℓ0 ≠ p, ℓ0 ∤ a, adjoined (Q(R[ℓ0])) to force
a_q ≢ 0 (mod ℓ0), and with Q(√-1) only when a is even, the proof of N3 goes through verbatim
(if a is odd, (T) at q follows from the transport of Frobenius on R[2]: a_q odd). Call this
**N3'**: under (G1), (G2), the primes q ∉ S with Frobenius class C_φ in M_{t0} give
certificates (q, t0 mod q), and have positive density. For the seed (23, 9) with t0 = w the
paper's prop:chebotarev is the instance (a = 3 odd). Not covered: p ≡ 1 (mod 4) with a even
(the j = 1728 clause of (T) is then not transported by any field used here), and
J_1(w̄) = J_1(5) (no closed-form sibling sign).

### 4.2 Relative statement (N6)

**N6.** Let (p, w̄) and t0 satisfy the hypotheses of N3' (or let them be (23, 9) with
t0 = w = -729/11 and M the paper's M), with comparison field M, Frobenius φ at p and
propagated set P. Let f ∈ Q(v) be nonconstant, j0 = J_3(t0), and write f - j0 = g/h with
g, h ∈ Z[v] coprime, g nonconstant. Suppose

    (Loc) g has a root α ∈ Q̄ with ι_p(α) ∈ Q_p;

or, more generally,

    (Gal) there is σ ∈ Gal(MΩ/Q), Ω the splitting field of g, with σ|_M ∈ C_φ and σ
          fixing a root of g.

Then the set of v ∈ Q such that every elliptic curve without CM over a number field with
j-invariant f(v) has ΠGriff³(E⁵) infinite-dimensional over Q̄ and C contains a set of natural
density one in Q (ordered by height); f(v) is a CM j-invariant for only finitely many v.

*Proof.* (Loc) ⇒ (Gal): let D ⊂ Gal(MΩ/Q) be the decomposition group of the prime given by
ι_p. Restriction maps D onto the decomposition group in Gal(M/Q), which is ⟨φ⟩ since M is
unramified at p; pick σ ∈ D with σ|_M = φ. Every element of D fixes each x ∈ MΩ with
ι_p(x) ∈ Q_p, in particular α. (No ramification hypothesis on Ω at p is needed.)

Given (Gal), let S_f be S together with the primes ramified in MΩ, those dividing the leading
coefficient of g, the resultant Res(g, h), and the denominator of j0. By Chebotarev the primes
q ∉ S_f with Frobenius class C_σ in Gal(MΩ/Q) have positive density; they lie in P. For
such q, some Frobenius σ' at a prime 𝔔 | q is conjugate to σ and fixes a root α' of g, so
ι_q(α') ∈ Q_q, integral as q ∤ lc(g), with residue r_q ∈ F_q, ḡ(r_q) = 0, and h̄(r_q) ≠ 0
since q ∤ Res(g, h). For q-integral v ≡ r_q (mod q), f(v) = j0 + g(v)/h(v) is q-integral and
≡ j0 (mod q), so N4 (resp. thm:per-prime) gives the property for non-CM curves with
j = f(v). lem:sieve(2) with one residue per q, density 1/(q+1), and Σ 1/(q+1) = ∞ over a
positive-density set of primes give density one exactly as in N5. CM: f nonconstant takes each
of the thirteen CM values at finitely many v. ∎

**N7 (lift-independent criterion).** If there is v̄ ∈ F_p with h̄(v̄) ≠ 0 at which
Ḡ - J_3(w̄)H̄ has a simple root, where f = G/H with G, H ∈ Z_(p)[v] and H̄ ≠ 0, then (Loc)
holds for every p-integral rational lift t0 of w̄.

*Proof.* J_3(t0) is a p-adic unit congruent to J_3(w̄); Hensel's lemma lifts v̄ to v ∈ Z_p with
G(v) = J_3(t0)H(v) and H(v) a unit, so f(v) = j0 and v is a root of g in Q_p. ∎

This is the precise form of Astra's "simple preimage over the seed's local field": simplicity
is what makes the condition depend only on the residue w̄, not on the chosen lift; for a fixed
lift, any Q_p-root suffices.

### 4.3 Instances (N8)

For j = 1728 - 3v² and the seed (47, 40): g = -3(v² - v0²) has rational roots, so (Loc) holds
with Ω = Q, and N6 reduces to N5. Any other rational lift t0' of 40 also works by N7
(v̄ = 17 is a simple root of -3v² + 1728 - 15 mod 47), at the cost of the field
Ω = Q(√(-3t0')); t0 ∈ -3Q^{×2} is chosen only so that Ω = Q.

For the seed (23, 9), t0 = w = (27/11)²·(-11): (1728 - j(E_0))/3 lies in 33·Q^{×2}, and 33 is
a non-square mod 23, so (Loc) fails; (Gal) also fails: Ω = Q(√33) ⊂ Q(ζ_3)·Q(√-11) ⊂ M, since
√-3·√-11 = ±√33, and φ fixes √-11 (-11 is a square mod 23) and moves √-3 (23 ≡ 2 mod 3), so
every σ with σ|_M ∈ C_φ moves √33 and hence moves both roots ±(rational)·√33 of g. This is rem:square-class seen
from the Galois side.

**N8.** Let d ∈ Q^×. If v_23(d) = 0 and (-d/23) = 1, or v_47(d) = 0 and (-d/47) = -1, then for
a density-one set of v ∈ Q every elliptic curve without CM over a number field with
j = 1728 - d·v² has ΠGriff³(E⁵) infinite-dimensional over Q̄ and C.

*Proof.* N7 with f = 1728 - dv². At (23, 9): 1728 - dv̄² = J_3(9) = 12 (mod 23) has a simple
root iff (1728 - 12)/d = -(9²+162-27)²/(9d) is a nonzero square mod 23, iff (-d/23) = 1 (as 9
is a square and 1728 - 12 ≢ 0). At (47, 40): (1728 - 15)/d = -(40²+720-27)²/(40d) is a nonzero
square iff (-40d/47) = 1 iff (-d/47) = -1 (40 a non-square). Then N6 with the paper's
prop:chebotarev (seed 23) or N3 (seed 47). ∎

For d = 3, (-3/47) = -1: N5. d = 1: (-1/47) = -1. The d that fail both conditions,
(-d/23) = -1 and (-d/47) = 1, are a quarter of the classes mod 23·47; for them nothing is
claimed.

## 5. Proved / imported / consistency-checked

Proved here (from the paper's lemmas and the imports below): the identity of section 1 as an
algebraic fact (also machine-checked); N1, N2, N3, N4, N5, N3', N6, N7, N8.

Imported from the paper (v0.5.0), used as stated:
- thm:cert47 (1) and (2) — the local certificate at 47 (itself resting on the bundle
  verification/conjugate-47 and Appendix C);
- prop:certificate-47 — cycle 40 → 33 → 43 → 29 → 31 → 23, predecessor 23, siblings 8 ± 2i,
  2152 points;
- lem:return including the conjugate case, lem:integral-model, lem:local-h1;
- lem:frobenius-criterion (proof reused in N1), lem:spread (proof reused in N2);
- lem:local-tower, prop:tower-at-p, lem:moduli, prop:sibling-sign (p ≥ 7 form);
- thm:certificate (incl. last assertion), thm:per-prime (proof reused in N4),
  lem:sieve(2), the partial-summation step of the proof of thm:density-one;
- the (T) discussion in machinery.tex (p ≡ 3 mod 4 ⇒ j = 1728 curves have trace 0);
- prop:chebotarev (for N8 at the seed 23).

Imported from the literature (as in the paper): Chebotarev density (Serre, §2.1, Th. 1);
Néron–Ogg–Shafarevich; Altman–Kleiman on relative Fano schemes; Hensel's lemma; the list of
thirteen rational CM j-invariants (Silverman). Deuring's supersingularity criterion is
mentioned in N5 only for a remark that is not used.

Consistency-checked only (bundle, never proof): J_1(40) ≡ 12, J_1(5) ≡ 24, 1728 ≡ 36 mod 47;
roots {40, 46} of Q̄_J at 47; Legendre factors (+1, -1) and ς_47 = -1; direct count
#R_{8+2i}(F_{47²}) = 2152 (PARI ellcard and a Python character sum); a_47(R_40) = 6; v0 mod 47
= 17 in the twelve classes; at the six primes q ≤ 800 with q ≡ 11 (mod 12), a_q(R_{t0}) ≡ 6
(mod 42) and the same 2-torsion type as at 47 (q = 23, 47, 239, 503, 659, 719): the
sibling-sign formula agrees with direct F_{q²} counts in all six, t̄0 is a non-square, the
v-residues are {±v̄0}; only q = 47 has the M'-pattern of φ, the others have ς_q = ±1 as their
Legendre symbols dictate. Nothing about Q_b at q ≠ 47 is checked: condition (4) at a
propagated prime rests only on N1 + lem:return.

## 6. Deviations from Astra's sketch

1. Lift. Astra: "a rational lift". Here: t0 = -1323 ∈ -3Q^{×2}, which makes
   (1728 - J_3(t0))/3 = v0² a global rational square, so the two residues ±v0 are available at
   every propagated prime without adjoining anything. The supervisor's hand check (two
   v-solutions at every propagated prime for t ∈ -3Q^{×2}) is confirmed and strengthened.
2. "Preserve the nonsquare marking condition instead of the square condition." Not needed for
   the certificate property: after C1379 good residues allow either marking type and the spread
   argument works at split and inert primes alike (N2). Non-squareness of t̄0 is automatic from
   t0 ∈ -3Q^{×2} and q ≡ 2 (mod 3), and matters only for reaching the family.
3. Trace condition for even trace: Q(√-1) in M_47, transporting 47 ≡ 3 (mod 4). Confirmed.
4. Sibling sign: J_1(40) ≡ 12, J_1(5) ≡ 24 (mod 47) confirmed (two programs). Also needed:
   J̄ ≠ 0, 1728 (12 ≠ 0, 36) and the global y0 with residue 46 = 729/23 in M'.
5. "Two solutions mod p outside finitely many p": exactly the two residues ±v̄0 at every
   q ∈ P_47 (no extra exceptions beyond S), since v0 is q-integral and nonzero mod q there.
6. Generalization: Astra's "simple preimage over the seed's local field, adjoined to the
   comparison field". Proved form: any Q_p-root of f(v) = J_3(t0) for the chosen lift (N6
   (Loc)), or the Galois condition (Gal); nothing needs to be adjoined beyond Ω, and Ω need
   not be unramified at p (decomposition-group argument). Simplicity enters only to make the
   condition independent of the lift (N7). The general propagation (N3') needs (G1)
   "a odd or p ≡ 3 mod 4" and (G2) J_1(w̄) ≠ J_1(5), which Astra did not state.

## 7. Evidence bundle

Location: notes/C1382/. Tools: Python 3 standard library (c1382_checks.py) and PARI/GP
(c1382_replay.gp), both from the paper's pinned `detector` dev shell. Ergodis (native and
Evolve) was not used: it is a discrete-optimization, relational-query and SAT solver, and these
checks are rational-function identities, exact rational arithmetic, factorization and
finite-field elliptic point counts, which it does not express (as recorded in the paper's
verification README and in C1378/C1379).

Replay (repository root):

    nix develop ./papers/sym5-griffiths-density#detector --command \
        python3 notes/C1382/c1382_checks.py --check
    nix develop ./papers/sym5-griffiths-density#detector --command \
        sh -c 'gp -q -f notes/C1382/c1382_replay.gp </dev/null | diff - notes/C1382/c1382_replay.txt'
    (cd notes/C1382 && sha256sum -c SHA256SUMS)

| File                | Role                                              | Bytes |
|---------------------|---------------------------------------------------|-------|
| c1382_checks.py     | generator and `--check` (standard library only)   | 12539 |
| c1382_checks.json   | canonical output (sorted keys, no timestamps)     |  3626 |
| c1382_replay.gp     | independent PARI/GP replay, no shared code        |  2865 |
| c1382_replay.txt    | its output                                        |   759 |

SHA-256 values are in notes/C1382/SHA256SUMS (all four files tracked; none matched by
.gitignore). Run time: about ten seconds each. Independence: the PARI replay recomputes
the identities, t0, v0, j0, J, the factorizations, the bad primes (via ellglobalred), the
47-adic facts (ellap, polrootsmod, kronecker, ellcard over F_{47²}) and the CM list with its
own arithmetic; the small-prime table is Python only.

What the bundle certifies: the finite statements listed in section 5 under
"consistency-checked" and the exact values of section 1. What it does not certify: the
Chebotarev class of any q, any property of Q_b, condition (4) at q ≠ 47.

## 8. ej + tt closeout and mystery ledger

ej (cheap upgrades taken): N8 (all j = 1728 - d·v² with (-d/23) = 1 or (-d/47) = -1) is a
direct instance of N6/N7 and is recorded as proved; the observation that Q(√-11) and the
"-11 square" clause of lem:spread are redundant after C1379 is recorded for phase 2. Not taken:
using all 2ν cycle residues per prime (bigger local densities; not needed); a certificate at
a seed with p ≡ 1 (mod 4) and even trace (would need a new transport of the j = 1728 clause).

tt (what an expert would ask):
- Is the density of P_47 effective? [M_47 : Q] is not computed (Q_b's degree would follow
  from the image of Galois on R_{t0}[7], as in rem:equidistribution, which is not used). The
  density-one statements are ineffective, as in the paper (open problem 4).
- Does N6 cover every family? No: the families j = 1728 - d·v² with (-d/23) = -1 and
  (-d/47) = 1 are reached by neither seed; a third seed with the right square class would
  cover them. More generally N6 needs, for some available seed, a p-adic solution of
  f(v) = J_3(t0).
- Is the square-class obstruction intrinsic to the method or to the seeds? From the Galois side
  (4.3) it is the statement that φ moves √(-(1728-j0)/3)-type elements; it is a property of
  each seed's Frobenius, not of the families.

Mystery ledger.

| Item                                                                | Status                                                                                       |
|---------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| Why t ∈ -3Q^{×2} gives family members                               | Settled: the double cover v² = (1728-J_3(t))/3 is branched only at 0, ∞; c ↦ (t, v) params. |
| 83 divides both disc(R_{t0}) and num(J - J_1(5))                    | Settled: t0 - 5 = -2^4·83 and J_1(t) - J_1(5) vanishes at t = 5.                             |
| H^1(F_47, A) is a line (plane at 23)                                | Settled: Frobenius eigenvalue 5 mod 7 has order 6; only i = 2 gives 1. Not used.            |
| (23, t0 mod 23 = 11): a = 6, ς = -1, period 4                       | Open, not relied on: conditions (2), (4) at 23 for 11 unchecked. Incidental; for the lane's discovery track (outside this phase's allowed paths, so recorded here). |
| Density of P_47; [M_47:Q]                                           | Open, not needed; open problem 4 of the paper.                                               |
| Families with (-d/23) = -1, (-d/47) = 1                             | Open; needs another seed (e.g. the uncertified (53, 2) of C1379's ledger, if its class fits). |
| p ≡ 1 (mod 4), even trace in N3'                                    | Open: transport of the j = 1728 clause of (T) not available; hypothesis (G1) kept.           |

No other mystery remains in the argument.
