# C1422 gate 4: literature read for Theorem P inputs (I1–I3)

Lane: `clebsch`. Card C1422. Date 2026-12-09. Scope: bounded full-text read of the sources behind
`gate4.md` §5.3 items 2–3 and the Wei–Yu step of §3.2. Not a novelty audit; no absence claim rests
on it, but read depths are recorded per `notes/literature-audit-conventions.md`.

**Summary.** 7 sources consulted, 0 at full text, 7 `partial` (arXiv PDFs, all already in the shared
cache; fresh re-fetches of Druel and Iliev–Markushevich were byte-identical to the cached blobs).
Published versions were not read for any source. Quotes below are from `pdftotext` extractions
(superscripts/subscripts flattened, e.g. `J2(X)` = J²(X), `C34` = C₃⁴); passages were located by
keyword search and read in context.

Verdicts (relative to `gate4.md`):

| Q  | Topic                                        | Verdict                                                     |
|----|----------------------------------------------|-------------------------------------------------------------|
| Q1 | c₂ : M₀ → J² open immersion, who/hypotheses  | confirmed (over ℂ only; see gap G1)                         |
| Q2 | image / complement of M₀                     | differs: complement is the ample divisor F+F, not −F        |
| Q3 | Aut(X)-equivariance of c₂                    | not stated in any source; follows from functoriality        |
| Q4 | Pfaffian ↔ bundle correspondence             | confirmed, assembled from several statements (no one-liner) |
| Q5 | Wei–Yu maximal groups, A₅, Y₆ equation       | confirmed list; A₅ filter is our inference; gap G3          |
| —  | A₅-invariant instantons in these sources     | not found                                                   |

## Source records

| Key                  | Source                                                      | Version read | SHA-256 (cache)    | Depth   |
|----------------------|-------------------------------------------------------------|--------------|--------------------|---------|
| `arXiv:1212.6790`    | Ze Xu, A remark on the Abel–Jacobi morphism for the cubic threefold | v1 (30 Dec 2012) | `932444f65a035d16…` | partial |
| `arXiv:math/0002058` | S. Druel, Espace des modules des faisceaux semi-stables de rang 2 … c1=0, c2=2, c3=0 … cubique lisse de P4 | v2 (2 May 2000) | `f9ce101a4ebdc9cd…` | partial |
| `arXiv:math/9809140` | D. Markushevich, A. S. Tikhomirov, The Abel–Jacobi map of a moduli component of vector bundles on the cubic threefold | v3 (13 Aug 1999) | `04242e32b3e8950e…` | partial |
| `arXiv:math/9910058` | A. Iliev, D. Markushevich, The Abel–Jacobi map for a cubic threefold and periods of Fano threefolds of degree 14 | v1 (11 Oct 1999) | `bd141b86f38ba1b9…` | partial |
| `arXiv:math/9910030` | A. Beauville, Determinantal hypersurfaces                   | v2 (2 May 2000) | `1ba560a5634f2ae1…` | partial |
| `arXiv:math/0005017` | A. Beauville, Vector bundles on the cubic threefold         | v1 (2 May 2000) | `18ff765599773594…` | partial |
| `arXiv:1907.00392`   | Li Wei, Xun Yu, Automorphism groups of smooth cubic threefolds | v2 (2 Aug 2019) | `af0c873f9b794d85…` | partial |

Full hashes: `python3 /tmp/persistent/tavis/lit-search/bin/litcache.py get <key>`.

Sections read (page numbers are PDF pages of the arXiv version, located by per-page `pdftotext`):

- Xu: abstract, §1 opening, proof of Thm 2.1 (p. 3), reference list. Xu's sentence cites "[6], [9]
  (see also [1])" = Druel, Iliev–Markushevich, Beauville *Vector bundles* — **not** MT.
- Druel: §1 (Thm 1.4 p. 2, (1.9)), Cor 2.6 (p. 4), Thm 3.5 (p. 7), Lemme 4.7 and Thm 4.8 with
  proof (pp. 10–11).
- MT: abstract and intro (pp. 1–2), §5 definition (20) of M₀ (p. 21), Thm 5.6 statement (p. 23);
  keyword search for hypotheses ("general cubic", "degree").
- IM: intro (pp. 1–2), Thm 2.1, Thm 2.2 (p. 9), Thm 3.2 and Cor 3.3 (p. 15), Cor 5.1 statement and
  opening of proof (p. 21).
- Beauville *Determinantal*: (1.6) (p. 4), Thm B (p. 6), Cor 2.4 (p. 8), §8.1–8.8 (pp. 21–23).
- Beauville *Vector bundles*: intro (p. 1), §1 Prop 1.1, Cor 1.3 (p. 3), Prop 2.3 (p. 5), Prop 5.2
  with proof (p. 11), §6.1–6.6 (pp. 12–13).
- Wei–Yu: abstract and Thm 1.1 (p. 1), Example 3.1 (1), (5), (6) (pp. 3–4), Thm 3.2 (p. 4),
  Thm 8.2 and its proof (p. 14); keyword search "A5|alternating".

Bibliographic data for the published versions, as given in Xu's reference list (not verified
against the journals): Druel, IMRN 19 (2000) 985–1004; Iliev–Markushevich, Doc. Math. 5 (2000)
23–47; Markushevich–Tikhomirov, J. Algebraic Geom. 10 (2001) 37–62; Beauville, *Vector bundles on
the cubic threefold*, Contemp. Math. 312 (2002) 71–86. No published data consulted for
*Determinantal hypersurfaces* or Wei–Yu; none asserted.

## Q1. c₂ on locally free stable sheaves is an open immersion

- **MT Thm 5.6 (p. 23)**, X general (§5: "Let X be a general cubic threefold"): "(iii) There exists a
  quasi-finite étale morphisme Ψ : M−→J1 (X) such that Φ = Ψ ◦ φ." MT prove étaleness only, not
  degree one. Their M₀ (20): "E is stable and locally free; (ii) h1(E(−1)) = h1(E(1)) = h2(E(1)) =
  h2(E ⊗ E) = 0".
- **IM Thm 3.2 (p. 15)**: "Let X be a nonsingular cubic threefold. Then the degree of the étale map
  Ψ from Theorem 2.1 is 1. Equivalently, all the fibers of the Abel–Jacobi map Φ are isomorphic to
  P5." **Cor 3.3**: "The open set M ⊂ MX (2; 0, 2) in the moduli space of vector bundles on X
  parametrizing those stable rank 2 vector bundles which arise via Serre's construction from normal
  elliptic quintics is isomorphic to an open subset in the intermediate Jacobian of X."
  **Cor 5.1 (p. 21)**: "M, H are irreducible and the degree of Ψ is 1 not only for a generic cubic X,
  but also for every nonsingular one." (Proof relativizes over "a small analytic (or étale)
  connected open set U" of smooth cubics: complex-analytic, so over ℂ.)
- **Druel Cor 2.6 (p. 4)**: every stable rank-2 bundle with c₁=0, c₂=2 "est associé à une quintique
  elliptique lisse non dégénérée par la construction de Serre" — so IM's M is all of the stable
  locally free locus. **Thm 4.8 proof (p. 11)**: c₂ "est birationnel ([I-M] thm. 3.2) et induit un
  isomorphisme par restriction à l'ouvert des fibrés stables (2.6 et [M-T])."
- **Beauville VB Prop 5.2 (p. 11)**: "c2 induces an isomorphism of M onto an open subset of J2 (X)."
  Proof: c₂ étale (Prop 2.3 [M-T]) and the fibres of α connected (Prop 4.4), "so c2 has degree one,
  hence is an open embedding." Standing hypothesis (§1): "X denotes a smooth cubic threefold (over
  C), and M the moduli space of stable rank 2 vector bundles on X with c1 = 0, c2 = 2 (in this
  situation "stable" simply means H0(X, E) = 0)."
- **Xu (p. 3)**: "letting M0 be the open subset of MX (2; 0, 2) parametrizing locally free stable
  sheaves, the restricted morphism M0 → J(X) is an open immersion."

Who proves injectivity: Iliev–Markushevich (degree one; every smooth X via Cor 5.1), combined with
Druel Cor 2.6 (all stable bundles come from normal elliptic quintics); Beauville VB Prop 5.2 gives
an independent simplified proof. MT supply étaleness only. All over ℂ.

**Verdict: confirmed** for X smooth over ℂ. Target is canonically the torsor J² of 1-cycle classes
of degree 2 (Beauville Det. (8.7): "a twisted intermediate Jacobian Jk(X), which parametrizes
one-dimensional cycles on X with cohomology class kℓ ; this is a principal homogeneous space under
the usual intermediate Jacobian J0(X)"), matching gate4's J^{(2)}. Druel instead writes c₂(E_t) −
c₂(E_{t₀}) into J(X) (a translate). Minor: gate4 step 4 lists MT among the open-immersion sources;
MT give étale only, and Xu's citation does not include MT.

## Q2. Image and complement

- **Druel Thm 4.8 (p. 11)** (= Thm 1.4): "MX est isomorphe à l'éclatement d'un translaté de la
  surface −B dans la jacobienne intermédiaire de X." Proof: the closure of the stable
  non-locally-free sheaves (from smooth conics, Thm 3.5) "est contracté sur un translaté de −B dans
  J(X)"; on the divisor of strictly semistable sheaves (graded I_ℓ₁ ⊕ I_ℓ₂, Thm 3.5) c₂ is
  "génériquement finie et le morphisme c2 est donc un isomorphisme au point générique du diviseur".
- **Beauville VB §6 (pp. 12–13)**: boundary M̄ ∖ M = A ∪ B, A = sheaves from smooth conics, B =
  I_ℓ ⊕ I_ℓ′ "parametrized by the symmetric square of F". "The morphism c2 maps B onto the divisor
  F + F in J2 (X) and thus contracts only one irreducible divisor, namely A which is mapped onto the
  smooth surface F2." **Thm 6.3 [D]**: "The map c2 : M → J2 (X) is isomorphic to the blowing up of
  J2 (X) along the Fano surface F2." **Cor 6.4**: "c2 induces an isomorphism of M onto the
  complement of the divisor F + F in J2 (X)." Remark 6.5: F + F "is algebraically equivalent to 3θ
  … an ample divisor"; Cor 6.6: "The variety M is affine." (F2 ⊂ J² is the image of conics, ≅ F;
  "Any conic in X is linearly equivalent to a sum of two (incident) lines, so F2 is contained in
  F + F".)

So the image of the locally free stable locus is **J² ∖ (F+F)**, the complement of an ample divisor
≡ 3θ. Points of (F+F) ∖ F₂ are c₂ of the strictly semistable I_ℓ ⊕ I_ℓ′; points of F₂ are blown up
(conic sheaves). It is **not** true that every point outside a translate of −F is an instanton class.

**Verdict: differs** from the "consequence worth recording" in gate4 §5.3 as phrased ("every
A₅-fixed point of J^{(2)} is the class of an instanton" via "Druel's description of the image").
Auditor's inference (not in the sources; to be checked before use): the consequence can be rescued
for the irreducible A₅ action. With c₂ : M̄ → J² the blow-up along F₂ and A₅-equivariant (Q3), an
A₅-fixed z ∉ F₂ has a unique, hence A₅-fixed, preimage in M̄. If that preimage is the S-class
I_ℓ ⊕ I_ℓ′, then {ℓ, ℓ′} is A₅-stable, so each line is A₅-fixed (A₅ has no index-2 subgroup), giving
a 2-dimensional invariant subspace of the irreducible 5-dimensional representation: impossible. If
z ∈ F₂ ≅ F (conic ↔ residual line, equivariant), z corresponds to an A₅-fixed line: impossible.
Hence every A₅-fixed point of J² lies in c₂(M₀) for any smooth X whose A₅ acts irreducibly on ℂ⁵.
This needs the equivariance in Q3 and the equivariance of the S-equivalence description; record as
the auditor's argument, not as a citation.

## Q3. Aut(X)-equivariance

Searched all seven texts for "automorph|equivarian|fixed point|invariant instanton|A5|icosahedr":
no statement of Aut(X)-equivariance of c₂ or of the blow-up description. **Verdict: not stated;
follows from functoriality of c₂** (for g ∈ Aut(X), g* preserves rank, Chern classes, local
freeness and Gieseker (semi)stability since g*O_X(1) ≅ O_X(1), and c₂(g*E) = g*c₂(E) in CH², with
the Abel–Jacobi map to the canonical torsor J² functorial). Clearly so; auditor's inference.

Related support for gate4 step 1 (Beauville Det. (1.6), p. 4): the minimal resolution "is unique up
to isomorphism, but this isomorphism is not unique in general; it is unique if max(ej) < min(di)
(in particular in the linear case) … If moreover every automorphism of F is scalar, we see that the
only pairs of automorphisms P ∈ Aut(L0), Q ∈ Aut(L1) such that PM = MQ are the pairs (λ, λ) for
λ ∈ k∗."

## Q4. Beauville: Pfaffian representations ↔ rank-2 bundles

- **Det. Thm B (p. 6)** (char k ≠ 2): a torsion-free ACM sheaf F on an integral hypersurface with an
  ε-symmetric invertible form F ⊗ F → O_X(d+t) admits a resolution 0 → L₀*(t) →M L₀ → F → 0 with
  M ε-symmetric; "Conversely, if a sheaf F on X fits into the exact sequence (B1), it is ACM,
  torsion-free, and admits an ε-symmetric invertible form".
- **Det. Cor 2.4 (p. 8)**: for "an ACM rank 2 vector bundle on X with determinant OX(d + t)" there is
  a skew-symmetric M with pf M = 0 defining X; "If H0(X, E(−1)) = 0 and t = −1, the matrix M is
  linear".
- **Det. Prop 8.2 (p. 21)** (X smooth of degree d in Pⁿ, n = 4, 5): (i) "X can be defined by an
  equation pf M = 0, where M is a skew-symmetric linear (2d) × (2d) matrix" ⇔ (ii) X contains an
  ACM codimension-2 submanifold V not in any degree-(d−2) hypersurface with K_V ≅ O_V(2d−2−n); "the
  rank 2 vector bundle E associated to V admits a minimal resolution 0 → OPn(−1)^{2d} →M OPn^{2d} →
  E → 0".
- **Det. Prop 8.5 (p. 22)**: "If k = k̄, every smooth cubic threefold can be defined by an equation
  pf M = 0, where M is a skew-symmetric linear 6 × 6 matrix."
- **Det. (8.6) (p. 23)**: "a rank 2 vector bundle E on X is associated to a normal elliptic quintic
  if and only if F = E(−1) satisfies det F = OX and H0(X, F) = 0; since Pic(X) = Z, this last
  condition means that F is stable … Let MX be the moduli space of stable ACM rank 2 vector bundles
  on X with trivial determinant; it is smooth of dimension 5 [M-T]. By a theorem of Druel [Dr], this
  is also the moduli space of stable rank 2 vector bundles on X with c1 = 0 and c2 = 2ℓ".
- **VB Prop 1.1 [D] and Cor 1.3 (p. 3)**: every [E] ∈ M has H¹(E(n)) = H²(E(n)) = 0 for all n (ACM)
  and "E admits a resolution 0 → OP4(−2)^6 →M OP4(−1)^6 → E → 0, where M is a skew-symmetric matrix
  with linear entries, such that X is defined by the equation pf(M) = 0."

**Verdict: confirmed, assembled.** For smooth cubic threefolds (k = k̄, char ≠ 2 for the
resolution; VB over ℂ): stable rank-2 bundles with c₁ = 0, c₂ = 2 (automatically ACM, Prop 1.1;
equivalently F = E with det trivial and H⁰ = 0) ↔ linear skew 6×6 M with pf M = equation of X, via
E(1) = coker M. Injectivity on isomorphism classes / up to equivalence of M is from uniqueness of
the minimal resolution ((1.6)) — no single sentence in either paper states "bijection between
Pfaffian representations up to equivalence and bundles"; the equivalence relation on M is not
spelled out in the passages read. IM Thm 2.2 (p. 9) gives the same correspondence via the kernel
bundle of a linear section of the Pfaffian cubic and says it is "unique modulo the action of
PGL(6)" only "For generic X, E".

## Q5. Wei–Yu

- **Thm 1.1 (= Thm 3.2), p. 1** (over ℂ): "A finite group G has a faithful action on a smooth cubic
  threefold if and only if G is isomorphic to a subgroup of one of the following 6 groups:
  C3^4 ⋊ S5, ((C3^2 ⋊ C3) ⋊ C4) × S3, C24, C16, PSL(2, 11), C3 × S5."
- **Example 3.1 (pp. 3–4)**: (1) Fermat X₁, Aut = C₃⁴ ⋊ S₅, order 9720; (5) Klein
  X₅ : x₁²x₂ + x₂²x₃ + x₃²x₄ + x₄²x₅ + x₅²x₁ = 0, Aut ≅ PSL(2,11), order 660; **(6) "Let X6 :
  {x1³ + x2³ + x3³ + x4³ + x5³ + x6³ = x1 + x2 + x3 + x4 + x5 = 0} ⊂ P5"**, G_{X6} = S₅ × C₃, order
  360 (generators given as 6×6 matrices; S₅ permutes x₁…x₅, C₃ scales x₆).
- A₅ appears only inside proofs (Thm 8.2, p. 14: simple quotient "M ≅ C2, C3, C5, A5, or A6").
  Wei–Yu do **not** list which maximal groups contain A₅, nor classify the cubics with A₅ ⊂ Aut.

Auditor's inference: by order, ((C₃² ⋊ C₃) ⋊ C₄) × S₃ (order 648), C₂₄, C₁₆ contain no A₅;
C₃⁴ ⋊ S₅, PSL(2,11), C₃ × S₅ do. **Verdict: confirmed** as gate4 §3.2 states it, and Y₆'s equation
confirms that its A₅ ⊂ S₅ acts on the 4-plane x₁+…+x₅ = 0 plus x₆ (4 + 1).

## Gaps

- **G1 (field).** Every source works over ℂ (Druel: "espace vectoriel complexe"; IM Cor 5.1
  analytic; VB "over C"; Wei–Yu "over the complex number field C"; Det. Prop 8.5 needs k = k̄).
  Theorem P is stated over char-0 k and uses c₂ over k̄. Transfer to arbitrary algebraically closed
  char-0 fields (Lefschetz principle / spreading out) is not in the sources; gate4 should say so.
- **G2 (Q2 consequence).** The image is J² ∖ (F+F). The "every fixed point is an instanton"
  consequence in gate4 §5.3 needs the auditor's argument in Q2 (no A₅-fixed lines for an
  irreducible A₅), not merely "Druel's description".
- **G3 (Wei–Yu is up to abstract isomorphism).** Thm 1.1 classifies abstract groups. gate4 §3.2
  concludes Aut(X_t) = A₅ from "only three maximal groups contain A₅" plus N_{PGL₅}(A₅) = S₅. The
  normalizer step covers overgroups that normalize A₅ (all of them inside C₃ × S₅ and PSL(2,11),
  where A₅ is maximal). Inside C₃⁴ ⋊ S₅ there are overgroups in which A₅ is self-normalizing (e.g.
  C₃⁴ ⋊ A₅: the A₅-module C₃⁴ = sum-zero part of 𝔽₃⁵ has no fixed vectors). Excluding
  Aut(X_t) ≅ such a group needs a separate argument (e.g. that a cubic with a faithful C₃⁴ ⋊ A₅ is
  Fermat, or a direct order-3 element analysis); Wei–Yu do not supply it. Auditor's inference.
- **G4.** Published versions of all sources unread; arXiv versions as listed.

## Forward relevance

No source discusses A₅-invariant instantons, group actions on M_X, or fixed points of
automorphisms on M_X or J (search above). Nothing to log.
