# Bring's curve: Old and New — bounded literature read (C1422)

Date: 2026-12-09. Scope: one source, five questions set by the dispatching agent. This read
supports positioning. It does not by itself support a novelty verdict.
Sources read at full text: 1 of 1 (the arXiv v1 preprint).

## Source record

| Field       | Value                                                                                   |
|-------------|-----------------------------------------------------------------------------------------|
| Authors     | H. W. Braden; Linden Disney-Hogg (Edinburgh), as given on the title page                |
| Title       | "Bring's curve: Old and New"                                                            |
| Key         | `arXiv:2208.13692` (shared lit cache, fetched 2026-07-19, status `ok`, 38 pp.)          |
| SHA-256     | `567eff9fb44ef3e59cc9ebed6de32806be91a756cffb152a0448e747346580d5` (re-hashed today)    |
| Version     | arXiv v1, 29 Aug 2022 (text stamp `arXiv:2208.13692v1 [math.AG] 29 Aug 2022`)            |
| Published   | arXiv abs page: "European Journal of Mathematics 10, 3 (2024)", DOI 10.1007/s40879-023-00706-0 |
| Read depth  | **full text** of v1 (pdftotext of the cached bytes), all of §§1–6 and the references     |
| Not read    | The published EJM version. Every verdict below is about v1. The arXiv abs page lists only v1. |
| Notebooks   | github.com/DisneyHogg/Brings_Curve (cited by the paper, not opened)                     |

The dispatching agent recalled the date as "around 2023". The arXiv date is 2022. The journal
year 2024 comes from the abs page, not from recall.
Page numbers below are the paper's printed page numbers, which match the PDF page numbers.

## 1. Jacobian: isogeny type, elliptic factor, conductor, 3-isogenies, CM

- **Isogeny type.** On p. 29, Prop. 4.4 ([RR92] §4, [Web05] Cor. 5.5): "The C-isogeny class of the Jacobian
  of Bring's curve is E^4." Prop. 4.5 ([Ser08] Ex. 8.3.2(b)): "The Q-isogeny class of the Jacobian
  of the P4-model of Bring's curve is (50a)^4." Over Q this is obtained from B/A4: "the Q-isogeny class of B/A4 is
  50a using the Cremona labels". Conductor: 50.
- **Isomorphism, not just isogeny.** On p. 30, Prop. 4.6 ([GAR00]): "The Jacobian of Bring's curve is
  isomorphic as a complex torus to E^3 × E" (the text has E_2^3 × E_1). The paper adds that this is not an
  isomorphism of principally polarized abelian varieties.
- **The elliptic curves.** On p. 8, Thm 2.12 ([RR92], [GAR00]): the period matrix is τ0·M with
  "j(τ0) = −29^3×5/2^5, j(5τ0) = −25/2", τ0 ≈ −0.5 + 0.186676i. On p. 9, eqs (6)–(7) give extra quotients
  with "j(15τ0) = −5^2×241^3/2^3" and "j(3τ0) = 5^3×211^3/2^15". The j = −25/2 curve is
  E2 = B/⟨(12)⟩ ≅ B/⟨(1324)⟩ (p. 25, eq. (17), and p. 23). It is also Weber's T: y² = 4x³ − 75x − 1475 (p. 23).
- **Isogeny class and the 3-isogeny.** On pp. 9–10: "Serre says that this curve (50H) and 50E ... with j(5τ0)
  are 15-isogenous over Q ... There is a complete Q-isogeny class of elliptic curves of order four
  with periods τ0, 3τ0, 5τ0 and 15τ0 [BK75]." The 3-isogeny is explicit on p. 26: the transposition quotient
  E2 = B/⟨(12)⟩ (j(5τ0) = −25/2) maps to E4 = B/⟨(12),(345)⟩ by "(345) : z → z + 1/3 ... the quotient map
  will be a 3:1 isogeny of elliptic curves and we have the period of E4 to be 15τ0". On p. 27 (Remark 4.3),
  (345) acts on E2 as an order-3 translation. Under this isogeny the 6 Weierstrass-point images on E2 go to 2 points on E4.
  E4 = B/⟨(12),(345)⟩ also arises as a quotient of the genus-2 curve C2 = B/⟨(345)⟩. The text on pp. 24–25 says:
  "To our knowledge this elliptic curve has not been previously noted in discussions of Bring's curve."
- **CM.** On p. 10: "It follows from the above that τ0 is transcendental. By a theorem of Schneider ...
  if j(z) is rational, z is either transcendental or an element of a quadratic imaginary field with class
  number 1. However, the j-invariants of elements of these fields are known to be integers, which doesn't
  occur in the case of τ0." This rules out CM.
- **Twists and fields of definition.** On p. 29: through the HC-model, B/⟨(12)(34),(13)(24)⟩ is in class 50b, and the
  two elliptic quotients of C2 are in class 450b. "50b and 50a merge over Q[√5], and ... 450b and 50a merge over
  Q[ρ]". Footnote 24: "The isogeny classes 450b and 50b merge over Q[√−15]."
- **Auditor's own check (not in the paper).** Take the dispatching agent's normalization j(R_z) = (z+27)(z+3)³/z.
  At z = −2 this gives −25/2. At the Atkin–Lehner image z' = 729/z = −729/2 it gives −25·241³/8 = j(15τ0).
  So the X0(3) involution through the dispatching agent's family sends E_{5τ0} to E_{15τ0}, which is the
  paper's explicit 3-isogeny E2 → E4 at the level of j-invariants.
  This is exact rational arithmetic done here. It assumes the dispatching agent's formula for j(R_z) and checks only j-invariants, not models.

## 2. Coverage of our objects

| Topic                                         | In v1? | Location and quote                                                                                                                                                                          |
|-----------------------------------------------|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Clebsch diagonal surface                      | Yes    | pp. 5–8, proof of Prop. 2.11: "there exists a coordinate system in which this cubic can be written as ... H3 = 0 = H1 (this is called 'the' Clebsch surface)". The 10 Eckardt points are "the permutations of [1 : −1 : 0 : 0 : 0]" [Edg78]. H2 = 0 "is in fact the Schur quadric corresponding to a distinguished double-six" [Dye95]. The map also appears in [Dol12, p. 557]. |
| Clebsch surface and Hilbert modular surfaces  | Passing | p. 13: the orbits of sizes 24, 30, 60 "are important when relating Clebsch's diagonal surface to Hilbert modular surfaces [Hir76, Bel04]". |
| Segre cubic threefold                         | No     | "Segre" appears only for the Segre embedding P1×P1 → P3 (p. 4). |
| S6, outer automorphism of S6                  | No     | Absent. The ambient P4 carries only the S5 permutation action. |
| Transitive S5 ≅ PGL2(F5)                      | No     | Only A5 ≅ PSL2(F5), on p. 29: "using the isomorphism A5 ≅ PSL2(F5) and [KR89, Example 2] one can find Jac B ∼ Jac C1 × Jac C2". There is no exotic S5 ⊂ S6. |
| Irreducible 5-dim A5 representation on P4    | No     | The P4 action is "the permutation representation of S5 acting on the subspace Σxi = 0" (p. 10), and the "standard irreducible 4-dimensional representation of S5" is conjugated to P1×P1 (p. 12). |
| Klein's icosahedral invariants                | Ternary only | p. 11, Thm 2.14 ([Dye95]): A5 acts on P2 through a 3-dim irreducible representation with invariants i2, i6, i10, i15. Bring's curve is the member 100·i6 − 13·i2³ (up to a factor of 1/12) of the Winger pencil i6 − λ·i2³ [Win25]. Klein's lectures [Kle88] are cited for the plane model (p. 3). |
| Cubic threefolds, intermediate Jacobians, Fano surfaces | No | Absent. "Prym" appears only as "Prym varieties of the Jacobian" in the isogeny decomposition [LR04] (pp. 29, 35). |
| Dye's hexagon, conics, A5                     | Yes    | p. 5, footnote 2: a "Clebsch hexagon" is a hexagon with 10 Brianchon points [Dye91]. Dye's pencil of sextics through the 6 vertices, with j² − j − 1 = 0. Footnote 12 (p. 15): transpositions correspond to Brianchon points. |

## 3. Correspondences with a cubic threefold or its Fano surface

None. The paper's only cubic is the Clebsch diagonal surface. It is used as the image of the
plane-cubic system through Dye's six hexagon vertices, so that the canonical model is
{H1 = H3 = 0} ∩ {H2 = 0} (pp. 5–8). The paper has no cubic threefold, no intermediate Jacobian, no Fano
surface, and no Prym construction tied to a threefold. Footnote 8 (p. 11) points to a related deformation:
"there is a 1-parameter family of dimension-4 A5-invariant principally polarised abelian varieties,
deforming Jac B [Zi21, LZ21]".

## 4. Modular-curve descriptions

- On p. 3: "one can write down Bring's curve as H/Γ0(2,5) where Γ0(2,5) = Γ0(2) ∩ Γ(5)". The HC-model comes from
  Hulek's surface parametrizing elliptic normal quintics [Hul87] and Craig's Ramanujan parametrization [Cra02].
  The attribution to Klein is from [Nar78].
- On p. 21: the genus-2 quotient C1 = B/⟨(12)(34)⟩ "is a model for the modular curve X0(50)", verified with an
  explicit X0(50) model [Shi95].
- On p. 9: τ0 is "a distinguished point in the modular curve X0(5)" [GAR00, RR92].
- Shimura curves and X(5): not mentioned. [Shi95] is Mahoro Shimura on X0(N) equations.
- On p. 2 the paper says it "will however not focus on either the modular aspects of Bring's curve or extension to
  positive characteristic here."

## 5. Other points for our setting

- **Open problem 1** (p. 35): "the isomorphisms in Figure 3 we have been unable to explain within the quotient
  structure of the curve. Perhaps this is something that the modular theory of the Bring's curve can
  shed light on." Concretely, B/⟨(12)⟩ ≅ B/C4 (both have j = −25/2; p. 25 says "It is not clear that there is any
  a priori reason") and B/⟨(12)(34),(345)⟩ ≅ B/V4 ≅ E1 (p. 25). On p. 30, the character relations (18) from [KR89]
  give only isogenies: "The reason why these isogenies are actually isomorphisms is not clear."
  Auditor's inference: an extra symmetry that does not lie in Aut(B) = S5 is a natural candidate here. Examples are a
  correspondence coming from the ambient S6 or Segre-cubic geometry, or from PGL2(F5) ⊂ S6. The paper does not suggest this.
- **Open problem 2** (p. 35): the even theta-characteristic decomposition 136 = 1+5+5+5+10+10+10+30+30+30 (Thm 5.9)
  is "purely numeric". The paper also notes a "'threeness' ... we have found no satisfying reason for".
- **Weierstrass points** (p. 15, Prop. 3.3 [Edg78]): there are 60, namely Bring ∩ {xi = xj}, with W345 = [1:1:α:β:γ], where
  α, β, γ are the roots of x³ + 2x² + 3x + 4. These lie on the 10 planes xi = xj, which are the images of the
  Eckardt-type hyperplanes of the Clebsch surface.
- **Tritangent planes** (pp. 31–32, Prop. 5.6 [Edg81]): 120 = 20+20+20+60 odd characteristics.
- **Invariant characteristic** (p. 33): the unique S5-invariant theta characteristic is Δ = 3a + b − c, which is
  Burns' A5-invariant one [Bur83]. [Bur83] is "elliptic modular surfaces and representations of finite groups".
- **Field of definition** (p. 8): "over Q there are no solutions to the equations defining Bring's curve in the
  P4-model". The birational map to the HC-model needs Q(ζ5).
- **References worth following** (from the paper's bibliography, not opened here): [Hir76] Hirzebruch, "Hilbert's
  modular group of the field Q(√5) and the cubic diagonal surface of Clebsch and Klein"; [Bel04]; [Bur83];
  [Hul87] on the Horrocks–Mumford bundle; [Mel03] Melliez on (1,5)-polarized abelian surfaces;
  [LZ21] Looijenga–Zi on the Winger pencil; [Zi21]; [Dye95]; [Dye91]; [KR89]; [LR04]; [GAR00]; [Ser08] Ex. 8.3.2.

## Verdict

The paper does not connect to the pencil X_t beyond the Clebsch diagonal surface. It never reaches the Segre cubic.
Its geometry stops at the Clebsch surface {H1 = H3 = 0} ⊂ P4 with the S5 permutation action. It has no S6,
no Segre cubic, no transitive PGL2(F5), no 5-dim irreducible representation, no cubic threefold, and no
intermediate Jacobian. What it supplies for our setting is arithmetic data:
Jac(Bring) ~_Q (50a)^4, and ≅ E_{5τ0}^3 × E_{τ0} as a complex torus. The j = −25/2 curve has no CM. The explicit
3-isogeny E_{5τ0} → E_{15τ0} comes from (345) acting by translation on B/⟨(12)⟩. In our normalization this
matches the X0(3) involution z ↦ 729/z at z = −2 (auditor's check). The paper also gives the X0(50) genus-2 quotient,
two unexplained quotient isomorphisms posed as open, and the H/Γ0(2,5) uniformization. It does not pre-empt any
pencil-level, S6-level or threefold-level statement. The coverage gap is that the published EJM 2024 version was not read.
