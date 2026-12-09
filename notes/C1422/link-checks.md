# C1422 cheap link checks: Klein at 11, Sym⁵ detector points, level three, Hermitian holonomy

Date: 2026-12-09. Lane `clebsch`. Exploratory; no paper edited; card state unchanged.
Scripts, outputs and hashes: notes/C1422/checks/ (`<name>.py`, `<name>.out`, `<name>.sha256`;
replay `sha256sum -c *.sha256`). Every command:
`taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy [--with numpy --with scipy] python -I <name>.py > <name>.out`.
SymPy (and NumPy/SciPy for check 4's numerical part) were used as the task brief directs, not
Ergodis; these are planning evidence, not paper evidence. Singular was not needed.

Dictionary (C1421): member h·s + 3c ↔ s + t·c, t = 3/h, z = h² (= the `sym5-griffiths-*`
parameter t), zT = 729; j_root(z) = (z+27)(z+3)³/z = J₃, j_quot(z) = (z+27)(z+243)³/z³ = J₁;
Fricke z ↦ 729/z.

| # | Link                                                | Verdict                                                           | Script                |
|---|-----------------------------------------------------|-------------------------------------------------------------------|-----------------------|
| 1 | Klein at 11 vs the Clebsch hexagon                  | exact identity (mostly assembled from known pieces)               | klein_at_11.py        |
| 2 | Sym⁵ base parameters and detector residues          | partial match (one exact reinterpretation, one coincidence at 47) | sym5_points.py        |
| 3 | Level-three exceptional set vs X₀(3) special points | partial match, exact                                              | level3_points.py      |
| 4 | Hermitian holonomy vs pencil parameter              | no link (exact one-point statement)                               | hermitian_holonomy.py |

## 1. Klein at 11 and the Clebsch hexagon: exact identity

Evidence (klein_at_11.out):

1. Klein's member 9s + (4 ± √−11)c reduces at the prime (√−11) of ℚ(√−11) to 9s + 4c over 𝔽₁₁
   (t² ≡ 16/81 ≡ 4 ≡ 9/5, the chordal value); 9s − (4 ± √−11)c reduces to 9s − 4c.
2. 9s ± 4c each have exactly twelve 𝔽₁₁-rational singular points on the sum-zero hyperplane. The
   Jacobian ideal has Hilbert function 5, 10, 13, 17, 21, 25, 29, 33 (degrees 1–8), that is 4d + 1
   from degree 3: the singular scheme is a degree-4 rational curve. The linear system of cubics on
   ℙ⁴ singular at the twelve points is one-dimensional, so the member is the secant (chordal) cubic.
3. Golden frame mod 11 (√5 ≡ 4, φ ≡ 8; and √5 ≡ 7): W_r = image of P_r = (I + S/r)/2. The conic
   w·w = 0 on ℙ(W_r) has twelve 𝔽₁₁-points; coordinatewise squaring q(w) = (w_ω²) − mean maps them
   bijectively onto the twelve singular points of 9s + 4c for r ≡ 4, and of 9s − 4c for r ≡ 7. So
   both Klein members 9s + (4 ± √−11)c land on the r ≡ 4 (φ ≡ 8) side.
4. q sends each hexagon point P_r e_ω to the vertex 6e_ω − 𝟙. Each coordinate hyperplane x_ω = 0
   contains exactly two points of Γ = q(conic), the images of the two points where the polar line
   w_ω = 0 of the hexagon point P_r e_ω meets the conic; on the conic q(w)_ω = w_ω², so the
   hyperplane is tangent there.
5. (ℙ(W_4), {P_4 e_ω}, w·w = 0) is projectively equivalent to `clebsch-rigidity`'s
   (PG(2,11), A, XZ = Y²): exactly 60 projective maps send the six frame points onto A (the
   stabilizer), and every one carries the invariant conic to XZ = Y². W_4, as a code, has minimum
   distance 4: it is the [6,3,4]₁₁ Clebsch code (row space of P_4).
6. Characteristic 0 over ℚ(√5) (exact, Gröbner reduction modulo w·w): for W_{+√5}, the member
   5s + 3√5·c vanishes and is singular on q({w·w = 0}); for W_{−√5}, it is 5s − 3√5·c (the other
   pairing fails). On W_{±√5}, Σ_ω q(w)_ω² = (2/15)(w·w)².

Reading. The conic of the hexagon and the quadric ½Σx² ⊃ Γ are restrictions of the one standard
form Σx² on the six-space, to W_r and to the sum-zero hyperplane; q pulls the second back to a
multiple of the square of the first. The polarity of `clebsch-rigidity` is therefore the polarity of
the standard form on W_r. The axes match in the strongest form: the polar of hexagon vertex ω is the
chord through the two fixed points of the Sylow-5 subgroup fixing ω, and q sends that chord's two
conic points to the two tangency points of x_ω = 0.

What is already in print internally. `chordal-conference-reconstruction` (`thm:pencil` (ii) and
`prop:twelve-points`) already has R_r = {[w_ω²] : w ∈ W_r, w·w = 0}, Σx² ⊃ R_r, the tangent
hyperplanes and "R_r(𝔽_q) = Z_r(𝔽_q) iff q = 11". The C1418 series review recorded hexagon = frame
of W_{±√5} mod 11. What these checks add: Klein reduces at 11 to h_r with r ≡ 4 specifically; the
explicit projective identification with the paper's A and XZ = Y² (60 maps, conic carried); the
pullback identity with constant 2/15; and the vertex map.

What does not match. The P⁴ picture has no three-dimensional code: the vertices 6e_ω − 𝟙 give the
[6,5,2] sum-zero code, not [6,3,4]₁₁. The code lives on W_r, upstairs of q.

Interesting statement if it holds: "Klein's cubic threefold has a model over ℤ[(1+√−11)/2] whose
reduction at √−11 is the secant variety of the squared Clebsch deep-hole conic, and Klein's
PSL₂(11) specializes to PSL₂(11) ⊂ PGL₂(11) = Stab(conic)." The model and reduction are checked. The
group statement is not: it needs the exact PSL₂(11)-model (gate 5 of the card).

## 2. Sym⁵ detector points: partial match

Locations (sym5_points.out). Fano-family base u: z = (5u² − 729)/(u² − 5), so u² = (5z − 729)/(z − 5).
The u-line is the double cover of the z-line branched exactly at the chordal point z = 5 (u = ∞)
and its Fricke image 729/5 (u = 0); u ↦ 27/u is Fricke; u² = 27 gives the five-A₂ point z = −27.

| Value                        | z         | special? | note                                                    |
|------------------------------|-----------|----------|---------------------------------------------------------|
| 176c2 fibre, u = 7           | −11       | no       | j_quot = −199794688/1331 = j(176c2)                     |
| its Fricke partner w         | −729/11   | no       | base of the all-depth paths; ≡ 9 (mod 23)               |
| second fibre u = 3/2         | 261, 81/29 | no      | Fricke pair                                              |
| density lift t₀              | −1323 = −3·21² | no  | on the d = 3 ray below                                   |
| (23, 9), cycle {9,1,13}      | mod 23    | no       | none of the cycle or its Fricke partners {12,16,3} is a special residue |
| (47, 40), cycle {40,33,43,29,31,23} | mod 47 | 33 ≡ 729/5 | Fricke partner of 33 is 5 (chordal)                 |

Rational CM points on X₀(3) in z: only −3, −27, −243, 27 (discriminants −3, −27, −12). None of
the base values is a cusp, Fricke fixed point, CM point, chordal or five-A₂ point.

Exact reinterpretation (identity). j_root(z) − 1728 = (z² + 18z − 27)²/z, so
j_root ∈ 1728 − d·ℚ^{×2} ⟺ z ∈ −d·ℚ^{×2} ⟺ h ∈ √−d·ℚ, that is, the member h·s + 3c is defined
over ℚ(√−d) with t ∈ √−d·ℚ. For d = 3, z = −3w² gives j_root = 1728 − 3v² with
v = 3w³ − 18w − 9/w. The three CM exceptions v = ±24, ±2024 of `sym5-griffiths-density`
`thm:quadratic-family` are w = 1 (Fermat, z = −3), w = 3 (five-A₂, z = −27) and w = 9 (Fermat's
Fricke image, z = −243). The density proof's t₀ = −1323 is w = 21, giving v = 191832/7 as printed.
The paper's "square-class obstruction" (`rem:square-class`) reads: a square residue means the marking
h = √z is p-adically rational, and such certificates cannot reach the ray t ∈ √−3·ℚ, because −3 is not
a square mod p ≡ 2 (3). Interesting statement: the d-families of the density paper are the rays
t ∈ √−d·ℚ of the pencil, and the d = 3 ray is the Fermat ray, carrying Fermat, five-A₂ and Fermat's
Fricke image as its only CM points.

Coincidence at 47 (exact, possibly incidental). The 47-cycle contains 33 ≡ 729/5, so
J₃(33) ≡ J₁(5) ≡ 24, and the sibling-sign factor J − J₁(5) of `machinery.tex` (Proposition on
ς) vanishes for the step 33 → 43. The certificate's condition (5) uses the predecessor 23 of 40, not
this step, so nothing in the paper breaks. `machinery.tex` l. 290 states that the cycles avoid 5. It
does not say the 47-cycle passes through 729/5 (not found in a bounded grep). The (23, 9)
certificate is the reduction of the paper's own base point w = −729/11, by construction.

## 3. Level three: partial match, exact

`sym5-griffiths-level3`: Y: z² = P₈(h) over X₀(9), w = h³ + 9h² + 27h (= our z), P₈ = (h² + 27)·sextic.
Res_h(P₈, w − w(h)) = (w + 243)² · (125w³ − 488000619w² − 2415399345w − 9685512225)² (level3_points.out).

- h² + 27 lies over w = −243, Fermat's Fricke image (j_root = −12288000, CM −27). This is the paper's
  "CM value −12288000" branch value.
- The cubic is exactly (numerator of J₁(w) − J₁(5))/(w − 5): the three other points of X₀(3) in the
  J₁-fibre of the chordal point z = 5. Its J₁-image is J₁(5) = 2¹⁴31³/5³ (cubed); its J₃-image is
  the irreducible cubic of the paper's Corollary (three irrational branch values). Its
  discriminant is −1 times a square.
- None of the cusps, ±27, −3, the Klein pair, or 5 itself lies in the branch locus.

So the finite branch data of the sibling-sign cover that lie over X₀(3) are the Fermat–Fricke CM point and the
J₁-siblings of the chordal point, and nothing else. This is consistent with the closed form
D(h) = 5J(J − J₁(5))δ(y)δ(729/x) of `sym5-griffiths-exceptional`, where J₁(5) already appears. The
pencil reading adds that the constants there are the chordal member and the Fermat member. The
exceptional curves themselves (X_{H₁}, X_{S₃}, Y) are covers, not points, and do not single out
Klein, z = 27, or the cusps. Interesting statement: "the level-three exceptional locus of the
Sym⁵ Griffiths problem is branched only over the Fermat and chordal members of the icosahedral
pencil, read on X₀(3)."

## 4. Hermitian holonomy: no link (exact one-point statement)

Exact: for a zero-diagonal 3×3 Hermitian block A with unimodular entries,
det(I + A/√5) = 2/5 + 2r_T/(5√5) and its characteristic polynomial is z³ − 3z − 2r_T. By
Cauchy–Binet, for any Hermitian order-6 conference matrix C the golden frame determinant is
300 det X_+(x) = 5s + 3√5·c_C on Σx = 0, with c_C = Σ_T r_T x_T. That is the triangle cubic with
phases, through Re of the holonomy. Complementary minors of the rank-3 projector give
r_{T^c} = −r_T. If c_C ∈ ⟨s, c_{S'}⟩ for a Paley pattern σ', then r_T = α + βσ'_T. Antisymmetry gives
α = 0, so |r_T| is constant, and `conference-cut-spectra` `thm:hermitian-landscape` (cutwise constancy ⟹
switching-equivalent to real) forces |r_T| = 1. So the frame cubic is in the icosahedral pencil only
at the real endpoint r_T² = 1 of the Pareto frontier, where it is the chordal member. The Pareto
parameter is not a function of t.

Numerical (400 least-squares solutions, residual < 10⁻¹¹; hermitian_holonomy.out): the
Cauchy–Binet formula holds to 3·10⁻¹³, and r_{T^c} = −r_T holds to 10⁻¹⁵. Every non-real
solution has exactly eight non-unit triangles, the eight faces of the octahedron of a perfect
matching, with one common |r_T| = ρ; the other twelve have r_T = ±1. So the Hermitian deformation
leaves the pencil along the octahedral cubic of a matching (a syntheme), not along c_S. Possible
statement (unverified exactly, possibly in Et-Taoui): "every Hermitian order-six conference matrix is
switching-equivalent to a real one twisted along a syntheme by one phase; its frame cubics form the
line s + (3/√5)(c_S − (1−ρ)c_oct)."

## Mystery ledger

| #  | Feature                                                          | Status                                                                                  |
|----|------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| L1 | Does Klein's PSL₂(11) specialize to PSL₂(11) ⊂ Stab(Clebsch conic)? | open; needs the exact PSL₂(11) model (card gate 5)                                     |
| L2 | 47-cycle through 729/5 (sibling-sign factor vanishes at 33 → 43) | exact; probably incidental; no effect on the certificate                                 |
| L3 | Discriminant of the chordal-sibling cubic is −□ (quadratic resolvent ℚ(i)) | unexplained; not pursued                                                     |
| L4 | Octahedral (syntheme) structure of Hermitian order-6 conference matrices | numerical; exact proof or literature check (Et-Taoui) not done                  |
| L5 | M8 of C1421 (176c2 at z = −11 and Klein both single out 11)      | unchanged: 176c2's base values are not special points; no link found                     |

## Coordinator note (2026-12-09): novelty classification of check 1

Check 1 (Klein's member reduces at √−11 to the chordal cubic over 𝔽₁₁, whose quartic carries the
Clebsch hexagon) is classical in substance: A₅ ⊂ PSL₂(11) on the twelve points of P¹(𝔽₁₁)
(Galois; Klein; Kostant 1995), Klein's cubic threefold and its PSL₂(11) symmetry (Klein 1879;
Adler 1978), the A₅-restriction placing it in the pencil (cited in Paper V), its bad reduction at
11, and Edge's construction of the hexagon. The explicit reduction-to-chordal statement and the
constant 2/15 are at most routine consequences. Use: an attributed remark in the dictionary
section and expository material for THREADS.md and the series coda; not a claimed result. The
paper's novelty rests on Theorem A (gate 2) and, if not in print, the X₀(3)/CM description (gate 4).
