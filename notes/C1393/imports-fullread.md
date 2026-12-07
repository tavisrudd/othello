# C1393 preliminary note: full-read audit of imported statements

Date: 2026-12-07. Target: `notes/C1393/prelim/c1393-prelim.tex` (state at commit 7c16dc885).
Scope: each imported statement is compared with the source text. The note's own arguments are
not judged, except for whether each import is used inside its stated hypotheses.

Verdict vocabulary: **holds** / **holds+check** (holds with the stated extra check) / **fails** /
**cannot determine**.

## Sources read

| Key                              | Version read                                                        | SHA-256 (cache blob)                                               | Read depth                                                                                                           |
|----------------------------------|---------------------------------------------------------------------|--------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| 10.1090/conm/767/15406 (Cadoret) | Author preprint from the author's IMJ page, pdfTeX date 2017-01-21  | `6d772d8d4bef171dcb51510f058310b883f1a50f26a0f7794252032afa0e1af9` | Full text. Page images checked for 2.1.3, Thm 2.6, Lemma 4.3, 4.4, Cor 4.4 (overlines are lost in the text layer)    |
| 10.4310/AJM.2000.v4.n4.a15       | Published scan, Asian J. Math. 4 (2000) 987-996, OCR text layer     | `bb30f877742d799abf55d016b32dcb5faf89cb01fcd984c9abab76e3dff82f45` | Full text. Page images checked for (1.1)-(1.5), Prop 3.1, its table, proof of (iii)                                  |
| 10.1515/crll.1997.492.93 (BST)   | Published scan (GDZ Goettingen), image only; OCR made in scratch    | `b8ee5a5780eea0122373dc1e64adee5315f22fb79f3c86f85d75fcf23e7e1609` | OCR of sections 0-6 and 9 read in full; section 7 read to p.119; rest of 7-8 and Table 9.3 not read. Images: see below |
| arXiv:2612.00332 (SS-families)   | v1, 30 Nov 2026                                                     | `38ce5dd7ca02d87b6ce5e0bc361ec6a70ca15c9bbff83b5111071c9fc264c291` | Full text                                                                                                            |
| arXiv:2612.00336 (SS-semistable) | v1, 30 Nov 2026                                                     | `422184f994994963a13cd7c9dd5c55b2289dd7beb99fdad3389819569cef7ee7` | Section 13 in full; Theorem C and the Ceresa paragraph of the introduction. Sections 2-12, 14 not read               |
| 10.1007/BF02864390 (Nori 1989)   | Published, fetched 2026-12-07 from ias.ac.in (open), added to cache | `b5966e26b632fe71245cbf894ed6e505d263e7b63cb64293f89229bb662c9db9` | Full text                                                                                                            |
| 10.1007/BF01405076 (Serre 1972)  | Scan (College de France), image only; OCR made in scratch           | `93970ed93730194af8bed0f1f59d29cbed061d20f34f4bcffc079ad8aedf01d5` | Partial: introduction p.260, fragments of section 2 (Prop 15-19). Not a full read                                    |
| 10.1007/BF02698692 (Serre 1981)  | Numdam scan with text layer                                         | `bfcda9821742b02801e4f1264750aebeb656141fbd53fb61b8662333e1491830` | Partial: section 8.4, pp.196-197 (Lemmes 15-18') only                                                                |
| arXiv:0812.0371 (Zhang)          | arXiv preprint                                                      | `e01d3c31193ff442141931a1c22371d4d4d6f24d4c641bcc5fdb5336d60c2c4c` | Partial: statement of Theorem 1.5.5 (p.16) only                                                                      |

BST page map: PDF page n is journal page n+91. BST formulas verified against page images:
(4.1)-(4.7) and Theorem 4.8 (pp.105-107), the parameter exclusion list on p.95, and every row of
Table 9.2 on pp.128-129.

Version risk, Cadoret: the note cites the published Contemp. Math. 767 chapter, but the copy
read is the 2017 author preprint (references still say "to appear", "in preparation"). The
published text was not obtainable. Item numbering (Corollary 4.4.2) and wording may differ in
print.

## Per-import table

| #  | Import as cited in the note                                   | Where the note uses it                         | Verdict          |
|----|---------------------------------------------------------------|------------------------------------------------|------------------|
| 1  | Cadoret, Cor. 4.4.2                                           | Step 1 (finite exceptional set); Thm 1.2 proof | holds+check      |
| 2  | Schoen 2000, Prop. 3.1 at (a,l)=(47,17)                       | Step 1; Section 4                              | holds+check      |
| 3  | BST, Table 9.2 (via Schoen)                                   | Step 1                                         | holds            |
| 4  | SS-families, Lemma 3.4                                        | Step 3                                         | holds            |
| 5  | SS-families, "Lemma 4.1" (Jac C_t isogenous to twisted cube)  | Introduction; Step 3; imports list             | fails as cited   |
| 6  | SS-families, Lemma 5.3                                        | Definition of x_t                              | holds+check      |
| 7  | SS-families, Lemma 5.4                                        | Step 3                                         | holds+check      |
| 8  | SS-semistable, Thm 13.2 and Rem. 13.6 (as described)          | Introduction                                   | holds            |
| 9  | SS-semistable, Lemma 13.3                                     | Step 5                                         | holds            |
| 10 | SS-semistable, proof of Thm 13.2                              | Step 5                                         | holds            |
| 11 | Nori 1989, Prop. 1 and main theorem                           | Introduction; Step 5                           | holds+check      |
| 12 | Serre's open image theorem (no citation given)                | Steps 2 and 4                                  | holds+check      |
| 13 | Finiteness of non-CM j in Q with small mod-17 image (no cite) | Definition of Phi                              | cannot determine |
| 14 | Specialisation of l-adic Abel-Jacobi classes (no cite)        | Step 3                                         | holds+check      |
| 15 | Sah's lemma; Chebotarev (no cite)                             | Step 2                                         | not checked      |
| 16 | Uncited: SL_2(F_17) image lifts to SL_2(Z_17)                 | Step 2                                         | cannot determine |
| 17 | Uncited: modified diagonal vs Ceresa, factor 3; Beauville     | Step 1; Step 3                                 | holds+check      |

## Details

### 1. Cadoret, Corollary 4.4.2 (preprint p.14)

Setting (1.1, 4.2): k a field of characteristic p >= 0, S smooth, separated, geometrically
connected over k; from 4.2 on "S is a curve"; f : X -> S smooth projective with geometrically
connected fibres; l != p; V := H^{2i-1}(X_{eta-bar}, Q_l(i)); V-tilde := V / V^{Lie(Pi-bar_V)}
with Pi-bar the geometric fundamental group (overline confirmed on the page image);
Gr-tilde^{i,1}_l(X_s) is the image of F^{i,1}_l(X_s) in H^1(Pi_s, V-tilde).

Statement: "(4.4.2) Assume k is finitely generated over its prime field. If p >= 0 (resp. p = 0),
then for all but finitely many s in S(k) (resp. for every integer d >= 1 and all but finitely many
s in |S|^{<= d}), the specialization morphism sp-tilde^1_s : Gr-tilde^{i,1}_l(X_eta) ->
Gr-tilde^{i,1}_l(X_s) is injective."

Hypotheses: k finitely generated; S a smooth separated geometrically connected curve; X -> S
smooth projective, geometrically connected fibres; Q_l coefficients; p = 0 for the bounded-degree
form. No further hypothesis: (SS) and (I) for V-tilde are supplied by section 3 and 2.8.4.

Use in Step 1: k = Q, S an open of the t-line, X = C_t^3, i = 2, d = 6. Holds, with these checks:
- The conclusion concerns V-tilde. The note states that the Lie invariants of H^3(C_t^3) vanish,
  which makes V-tilde = V. That vanishing is the note's own claim.
- The corollary gives injectivity on Q-subspaces with Q_l coefficients, hence "non-torsion".
- Non-vanishing of the generic class is not supplied by Cadoret; the note obtains it from t = 49.

Use in the proof of Theorem 1.2 (curve B, d = 6 deg(B/T)): holds with extra checks the note does
not state: B must be replaced by a smooth open subset, and B is geometrically connected only over
its field of constants k' (finite over Q), so the corollary is applied over k'; a point of degree
<= d over Q has degree <= d over k'. The cycles must be defined in CH(X_eta) tensor Q over k(B).

### 2. Schoen 2000, Proposition 3.1 (p.989; proof pp.989-991)

Setting: E_a : y^2 z = (a^2-4)x^3 + (2a^2-4a)x^2 z + (a^2-4)x z^2 (1.1);
C_a : x^4+y^4+z^4+a(x^2y^2+y^2z^2+z^2x^2) = 0 (1.3); rho = (pi, pi.sigma, pi.sigma^2) : C -> E^3;
Xi := rho(C) - (-1)_* rho(C) (1.5). P is the BST correspondence of BST 2.3 "made into an
idempotent by multiplying by 1/3". a-bar_l is a_l followed by J_l(A,Q) -> J_l(A,Q)/l, with
J_l(A,Q) = H^1(G_Q, H^3(A_{Q-bar}, Z_l(2))).

Statement: "(3.1) Proposition. Suppose that (a,l) in {(5,5),(1,7),(2/7,11),(5/2,13),(47,17)}.
(i) P_* H^3(E^3_{a,Q-bar}, Z/l(2)) is an irreducible G_Q-module. (ii) (Id-P)_* H^3(...) is
contained in the image of lambda^2_l. (iii) a-bar^2_l(P_* Xi_a) != 0. (iv) E_a^3 has good ordinary
reduction at l. (v) The class of Xi_a in CH^2_hom(E^3_{a,Q-bar})/l is non-zero."

Proof of (iii) (p.990): cites BST sections 3-5 and Theorem 4.8(1), the triples
"(a,l,p) in {(5,5,13),(1,7,29),(2/7,11,41),(5/2,13,43),(47,17,73)} ... summarized in
[Bu-Sch-Top, Table 9.2]", and the condition (3.2) CH^1(E_{a,F_p})[l^infinity] = CH^1(E_{a,F_p})[l].

Use: "the projected 17-adic Abel-Jacobi class of Xi_47 is not divisible by 17" matches (iii).
Holds, with these checks:
- "The mod-17 image contains SL_2(F_17)" is not part of statement (i); it is proved inside the
  proof of (i) (p.989-990, table row (47,17): (p,o_p) = (19,8) and (11,96)). The note's Section 4
  cites it as "Prop. 3.1(i)".
- Schoen's statement is for his curve E_47, not for E'_49. I checked by hand that E_47 is
  2-isogenous to a quadratic twist of E'_49: E_47 is a twist of y^2 = x(x^2+94x+2401), whose
  2-isogenous curve y^2 = x(x-192)(x+4) has root differences 4, 192, 196, proportional to
  1, 48, 49 for E'_49. So the mod-17 statement transfers. This check is mine, not in a source.
- The note's j(E'_49) = 13027640977/21609 = 2353^3/(3^2 7^4) is arithmetically correct.
- The identification of Schoen's class P_* Xi_47 with the note's x_49 is the note's own bridging
  argument (see item 17); no source states it.

Observation: Schoen's (1.4) prints the map as x/z -> (2(x/z)^2 + (y/z)^2 + a)^2, while BST (4.4)
has v = (2x^2 + a y^2 + a z^2)/z^2. Direct elimination from C_a agrees with BST. BST (4.3) and
(4.4) have the roles of v and w interchanged. Neither affects the imported data.

### 3. BST, Table 9.2 (pp.128-130) and Theorem 4.8 (pp.106-107)

Theorem 4.8(1) (image-verified): "Let l > 3 be a rational prime with (l,p) = 1. If
alpha_l(Gamma_* rho(C_{a,F_p})) in CH_0(E^3_{a,F_p})_hom is not zero, then cl_0(P_* Xi_a) in
H^1(G_Q, P_* H^3(W_{a,Q-bar}, Z_l(2))) = H^1(G_Q, Sym^3 H^1(E_{a,Q-bar}, Z_l)(2)) is not zero."
Standing hypotheses: a not in {-1, +-2}; p > 3 a prime of good reduction of E_a and C_a.
Table 9.2 column (6) (p.128): "two prime numbers p, l which satisfy the hypotheses of
Theorem 4.8".

### 4. SS-families, Lemma 3.4 (p.6)

"Suppose n e = sum a_i p_i in CH_0(C) for integers n, a_1..a_N and points p_i in C(K). Then for
any l, AJ_{C^3,l}(Delta_e) is torsion if and only if sum a_i AJ_{C^3,l}(Delta_{p_i}) is torsion."
Use: 4 e_0 = 2(P_1 + P_2), after base change to K(omega) (the proof itself passes to a finite
extension). Holds.

### 5. SS-families, "Lemma 4.1": fails as cited

In arXiv:2612.00332v1, Lemma 4.1 (p.7) is a statement about the metrized complete graph
Gamma_d(t, s_ij) and the order of the tropical Ceresa class. The statement the note needs is
**Lemma 5.1** (p.12): "Let Q = (0,0), P = (4-t,0), R = (t^2-5t+4,0) be the three points of order 2
on E_t. Then Jac(C_t) = E_t^3/G where G is the subgroup generated by (P,R,R), (R,P,R), (R,R,P)",
with E_t : y^2 = x(x+t-4)(x-t^2+5t-4) and T = P^1 minus {0,1,4,infinity}. Its proof is a
reference to Howe-Leprevost-Poonen, Prop. 15 (not read). Section 6.2 (p.16) identifies E_t with
(u+3)y^2 = x(x-1)(x-u), u = 1-t, the twist by 4-t of the note's E'_t.

The wrong number comes from SS-semistable section 13 (p.45), which itself writes "By [23, Lemma
4.1], E_d^3 is isogenous to the Jacobian of ...". The mathematical content holds via Lemma 5.1;
the three occurrences of "Lemma 4.1" in the note (introduction, Step 3, imports list) should read
Lemma 5.1, with t not in {0,1,4}.

### 6. SS-families, Lemma 5.3 (p.12)

"As Hodge structures, we have (wedge^3 H^1(C_t))^{S_4} = Sym^3 H^1(E_t)." Proof by Lemma 5.2 and
a Schur-functor computation (Magma).
Use: x_t lies in H^1(Q(t), Sym^3 T_l E_t(-1)), "the S_4-invariant summand". Holds with checks:
the source statement is rational Hodge-theoretic; the l-adic, Z_17-integral version and "the
projector has denominator dividing 144" are the note's own. The twist matches:
Sym^3 H^1(E)(2) = Sym^3 T_l(E)(-1).

Transcription defect in the note: P_{1,2} = [omega : omega^{+-2} : 1] gives [omega:omega:1] for
the lower sign, which is not on x+y+z = 0. The source (p.12) has P_1 = [omega : omega^2 : 1],
P_2 = [omega^2 : omega : 1].

### 7. SS-families, Lemma 5.4 (p.13)

"Let l be a prime and suppose that the elliptic curve E_t does not have complex multiplication.
If AJ_{C_t^3,l}(Delta_{P_1} + Delta_{P_2}) in H^1(G_K, H^3((C_t^3)_{K-bar}, Z_l(2))) is
non-torsion, then the class [Delta_{C_t}] in Gr_1(C_t^3) tensor Q is non-zero."
Hypotheses: K a number field in C, t in T(K) (so t not in {0,1,4}), E_t non-CM.
Use: from x_{t_n} non-torsion to "the Ceresa class kappa_n, pulled back to E^3, is non-zero in
Griff^1(E^3_{Q-bar}) tensor Q". Holds with these checks, none of which is in Lemmas 3.4/5.4:
- The conclusion is about the modified diagonal class in Gr_1(C_t^3) tensor Q over the number
  field K. Passing to Q-bar needs the lemma over every finite extension (available, since
  restriction has torsion kernel) and a limit argument.
- Passing from [Delta_C] to the Ceresa class needs Zhang, Theorem 1.5.5 (quoted for this purpose
  in SS-semistable p.1-2). Passing to E^3 along the isogeny needs the isogeny lemma (Nori p.195).
- t_n in T: for the levels N used in Step 5, t_N = r' mod p'_N with r' not in {0,1,4} by (W), so
  t_N is not 0, 1, 4. Step 2 does not state that the prime p_0 avoids 2, 3, 17 and residues
  0, 1, 4; Chebotarev allows this but the note should say so.

### 8-10. SS-semistable, Section 13 (pp.45-46)

Theorem 13.2: "Let t in Q^x and suppose that the following three conditions hold: (a) there
exists a prime q > 2 such that v_q(t) > 0, (b) the image of the Galois representation
rho_{E,2} : Gal_Q -> GL_2(Z_2) is Gamma(2), and (c) there exists a prime p = +-5 (mod 12) such
that v_p(t-1) > 0. Then dim_Q Gr_1(E^3_{Q-bar}) tensor Q = infinity." Here
E : y^2 = x(x-1)(x-1+t), non-CM. Remark 13.6: "When ordered by height, 100% of t in Q^x satisfy
the three conditions of Theorem 13.2" (stated without proof). The note's description holds.

Lemma 13.3: "Let A be a principally polarized abelian threefold over a field F, and let J be a
genus three Jacobian with an isogeny pi : A_d -> J, for some non-trivial quadratic twist A_d of
A, and let L = F(sqrt d). Let kappa in Gr_1(J) tensor Q be the canonical Ceresa cycle. Then
pi_L^* kappa in Gr_1(A_L) tensor Q lies in the chi-eigenspace for the action of Gal(L/F), where
chi is the non-trivial character." Proof: "See [18, Prop. 1]" (Nori).
Use in Step 5 with F = K_N, A = E'^3_{t_N}, d = d_N = 4 - t_N, J = Jac(C_{t_N}); non-triviality of
the twist is what the note's norm computation supplies. Holds.

Proof of Theorem 13.2: with L_n = K_n(sqrt d_1..sqrt d_n) and M_{n+1} = K_{n+1}(sqrt d_1..sqrt
d_n), the kernel of K_{n+1}^x/squares -> M_{n+1}^x/squares is spanned by d_1..d_n, and the norm
to K_n of d_{n+1} times any product of earlier d_i equals the norm of d_{n+1} modulo squares.
Lemma 13.5: d_{n+1} = 4(t_n + sqrt t_n + 1)/(sqrt t_n + 1)^2, norm t_n^2+t_n+1 up to squares.
The note's Step 5 uses this with K_N/K_{N-1} quadratic and earlier d_{N_i} in K_{N-1}; its norm
formula agrees with Lemma 13.5. Holds.

### 11. Nori 1989

Main theorem (p.195): "B^2(A_{F-bar}) tensor Q and R^2(A_{F-bar}) tensor Q are
infinite-dimensional", A the generic principally polarized abelian threefold (F the union of the
function fields of the level covers X(N) over C). The note says "very general abelian threefold",
the usual reformulation (SS-semistable uses the same words); Nori's text says "generic".

Proposition 1 (p.193): "For all g in Gal(F-bar/F), g theta = chi(g) theta", where
theta = f_{F-bar}(S(C')) in B^2(A_{F-bar}), f : A'_E -> A_E the isomorphism with
f.(1 x sigma) = (i_A x sigma).f, chi the character of E/F. It rests on the Lemma (p.193): the
Ceresa cycle S(D) in B^{g-1}(J(D)_{K-bar}) is Galois-invariant and i^* S(D) = -S(D).
Use: as the source of Lemma 13.3. Holds with a check: Proposition 1 is stated only for the
generic threefold and its twist A' = J(C'); the general twist-plus-isogeny form is SS-semistable
Lemma 13.3, whose proof is a one-line reference. Nori's argument uses only the Lemma and the
twisting relation, and the note's Remark 3.1 repeats that argument.
Isogeny lemma (p.195): f^* : B^k(Y) tensor Q -> B^k(X) tensor Q is an isomorphism for an isogeny.

### 12. Serre's open image theorem (no citation in the note)

Serre 1972, p.260, assertion (4): "Pour tout l in P, phi_{l^infinity}(G) est un sous-groupe
ouvert de Aut(E_{l^infinity})", for E without complex multiplication over a number field,
attributed there to Serre's McGill lectures, p.IV-11 (not in the cache, not read).
Use: 2-adic openness over K_0 in Steps 2 and 4 (E'_{t_0} non-CM since j is outside Phi). Holds;
the note needs a bibliography entry, and the primary source (McGill IV-11) was not read.

### 13. Finiteness of non-CM j in Q whose mod-17 image misses SL_2(F_17): cannot determine

The note gives no source. What was confirmed: Serre 1981, p.197, lists the cases for a proper
image (Borel; non-split Cartan; A_4, S_4, A_5; normaliser of a Cartan) and Lemme 18 excludes the
exceptional case for l >= 17 for non-CM E over Q ("le cas l = 17 est exclu grace au fait que
17 = 1 (mod 8)"). Not confirmed from any source read: finiteness of rational points on X_0(17)
and on the two Cartan-normaliser curves of level 17 (Mazur; Faltings with genus at least 2).
These are standard, but no source text was checked and the note cites none.

### 14. Specialisation of l-adic Abel-Jacobi classes (no citation in the note)

BST Proposition 3.1 (pp.103-105) covers it: K a non-archimedean local field with residue field
k, W -> S smooth projective with geometrically integral fibres. "Suppose that
H^{2r-1}(W_{k-bar}, Z_l) is torsion free. Then theta is an isomorphism and there is a
specialization map, sp, on Chow groups such that [the square with cl_0] commutes." Cadoret 4.2,
diagram (3), gives the Q_l version over a curve.
Use in Step 3: holds with checks: l != p, good reduction of C_{t_n} at p_n (p >= 5 and residue
not in {0,1,4}, BST p.106), and equality of the reduced cycles, which is the note's claim.

### 15. Sah's lemma, Chebotarev

No source cited in the note; none read. Standard statements.

### 16. Lift from SL_2(F_17) to SL_2(Z_17) (uncited; Step 2 "the 17-adic image contains SL_2(Z_17)")

Seen only as quoted in Serre 1981, p.197: "pour l >= 5, le lemme 3 de [40], p.IV-23" (McGill
lectures). Primary source not read. The note needs a citation.

### 17. Modified diagonal versus Ceresa cycle (uncited; Step 1 "AJ(Sigma_* Delta_e) = 3 AJ(C_e - (-1)_* C_e)")

Zhang, Theorem 1.5.5 (arXiv:0812.0371, p.16): f_{3*} Delta_xi = sum_s (3^{2+s} - 3.2^{2+s} + 3) X_s
with [k]_* X_s = k^{2+s} X_s, and Delta_xi = 0 iff X - [-1]_* X = 0 in Chow groups tensor Q.
The coefficient at s = 1 is 6 and the s = 1 part of X - [-1]_* X is 2 X_1, so the factor 3 is
consistent, for xi a (2g-2)-th root of the canonical class (the note's e_0). The statement is in
Chow groups tensor Q; the Griffiths-group form is asserted in SS-semistable p.1-2 with this
reference. Beauville's decomposition and Zhang are not in the note's bibliography.

## BST Table 9.2 verification (against page images)

| a   | t = a+2 | Ord | N_E       | (p, l) in Table 9.2 | Journal page | Schoen triple (a,l,p) | Match |
|-----|---------|-----|-----------|---------------------|--------------|-----------------------|-------|
| 5   | 7       | 1   | 2^5.3^2.7 | 13, 5               | 129          | (5,5,13)              | yes   |
| 1   | 3       | 1   | 2^5.3     | 29, 7               | 129          | (1,7,29)              | yes   |
| 2/7 | 16/7    | 1   | 3^2.7     | 41, 11              | 129          | (2/7,11,41)           | yes   |
| 5/2 | 9/2     | 2   | 2^5.3.7   | 43, 13              | 128          | (5/2,13,43)           | yes   |
| 47  | 49      | 2   | 3.5^2.7   | 73, 17              | 128          | (47,17,73)            | yes   |

The base point t = 49 is a = t - 2 = 47 (the note's C_t has coefficient t - 2; BST and Schoen
have coefficient a). The row a = 47 reads: Ord 2, N_E = 3.5^2.7, reduction I_{1:n}, I_0^*, I_{8:s},
L^{(Ord)}(2) = 14.38118, (p,l) = (73,17). For a = 47, p = 73: a is not -1, 2, -2 mod 73.

Normalisation against the Ceresa cycle: BST does not state any relation between Xi_a and the
Ceresa cycle of C_a. Its only mention of Ceresa is on p.97 ("The specialization technique of [Bl]
and (0.6) has a geometric precursor (cf. [Ce])"). BST defines only Xi_a = rho(C_a) -
[-1]_* rho(C_a) (4.6) and proves alpha(6 Gamma_* rho(C_{F_p})) = Gamma_* P_* Xi_{F_p} (Lemma 4.9,
with the unnormalised P, P^2 = 3P). Schoen calls his cycle "the Ceresa cycle ... constructed from
a particular genus 3 curve" without a normalisation statement. This agrees with the note's
"Boundaries" sentence that the l-integral normalisation is not determined.

## Imports that fail or cannot be determined

1. Item 5: "SS-families Lemma 4.1" is the wrong item number in arXiv:2612.00332v1; the statement
   is Lemma 5.1 (p.12). Content holds.
2. Item 13: finiteness for mod-17 images has no cited source; only the exclusion of the
   exceptional case was confirmed (Serre 1981, Lemme 18).
3. Item 16: the SL_2(Z_17) lifting lemma is used without citation; the primary source was not read.
4. Item 1 carries a version risk: preprint read, published chapter cited.

## For Tavis to look at himself

1. Cadoret, published Contemp. Math. 767 chapter: confirm that Corollary 4.4.2 exists with that
   number and the same wording (preprint p.14; definition of V-tilde in 4.4 on p.13).
2. Schoen 2000, p.989, Prop. 3.1 items (i) and (iii) and the table on p.990 column (47,17);
   p.990, proof of (iii), the triples and condition (3.2).
3. BST, p.128, Table 9.2 row a = 47 (last column 73,17); p.129 rows a = 5, 2/7, 1; p.128 row
   a = 5/2; p.106-107 Theorem 4.8(1); p.103 Proposition 3.1.
4. SS-families v1: p.12 Lemma 5.1 (not 4.1), Lemma 5.3; p.13 Lemma 5.4; p.6 Lemma 3.4; p.12 the
   points P_1, P_2 (the note's formula for P_{1,2} has a sign slip).
5. SS-semistable v1: p.45 Theorem 13.2; p.46 Lemma 13.3, Lemma 13.5, proof of Theorem 13.2,
   Remark 13.6; p.45 the citation "[23, Lemma 4.1]" that propagated the wrong number.
6. Nori 1989: p.193 Lemma and Proposition 1; p.195 isogeny lemma and Theorem.
7. Decide on citations for the uncited imports: Serre open image (McGill IV-11), SL_2 lifting
   (McGill IV-23, Lemma 3), mod-17 finiteness (Serre 1981 section 8.4 plus Mazur and Faltings),
   Zhang Theorem 1.5.5, Beauville, Sah.
