# Literature verification report: non-author sources for the manuscript

Date: 2026-12-06. Auditor: literature-verification sub-agent. Conventions: notes/literature-audit-conventions.md
(read depth vocabulary: full text / partial / review only / secondary only / abstract/metadata only).
Cache: /tmp/persistent/tavis/lit-search (keys and SHA-256 below). Bibliographic data below come only from
consulted sources (paper first page, arXiv API metadata, Crossref API, zbMATH Open API); the source of each
field is stated. Items marked **[inference]** are the auditor's own.

## Opening summary

- Sources examined for the 21 requested items: 26 primary works (several items cover two works) plus 6
  secondary works used to stand in for unreachable primaries.
- **Read at full text: 0.** Every primary was read `partial` (named sections), or `review only`,
  `secondary only`, or `abstract/metadata only`. No verdict here needs full text; pinpoints were read directly.
- Unreachable / not verified: Frey 1994 full text (paywall; statement known only via review and secondary);
  Stichtenoth (book; theorem number only via two secondary citations); Hartshorne Exercise IV.2.5 and
  Farkas–Kra (not consulted; the Hurwitz bound is instead verified in Hurwitz 1893 itself); Shimura's book
  Prop. 1.40 (not consulted); Imin Chen 1998 and Baran 2010 (not consulted; genus formulas for X_0 and X_sp^+
  verified only as quoted by Rebolledo–Wuthrich); Faltings 1983 (metadata only); Sutherland–Zywina 2017
  (abstract/metadata only). MathSciNet: NOT COVERED (no access).

### Discrepancies with the claims in the request (load-bearing)

1. **arXiv:1402.3498 is not by Baran.** It is M. Rebolledo and C. Wuthrich, "A moduli interpretation for the
   non-split Cartan modular curve", Glasgow Math. J. 60 (2018) 411–434. Prop. 13 (p. 10 of arXiv v2) is theirs;
   the X_0 and X_sp^+ formulas after it are quoted "see for instance [Shi94] and [Che98]" (Shimura's book,
   Imin Chen PLMS 1998). Baran's own paper is [Bar10] = J. Number Theory 130 (2010) 2753–2772.
2. **Serre 1972 DOI.** The cache key 10.1007/BF01405076 is wrong: Crossref resolves it to "Annonces", Acta
   Neurochirurgica 15 (1966). The correct DOI is **10.1007/BF01405086** (Crossref: Invent. Math. 15, no. 4,
   259–331). The cached bytes themselves are the correct Serre paper. The cache entry was not changed.
3. **Frey Prop. 2 assumes a rational point.** Per Clark (arXiv:math/0510239, proof of Thm 5) Frey's original
   Prop. 2 carries "the extra hypothesis that there exists P0 ∈ C(K)", used to define C^(d) → Jac(C);
   Cornelissen–Kato–Kool (arXiv:1211.2681, Rem. 10.2) also speak of "a hypothesis of Frey". This is secondary
   (Frey's text unread). EHK Theorem 9 states the result with **no** rational-point hypothesis and with
   **geometric** gonality γ(X) (minimal degree of X_C → P^1_C). [inference] The rational-point hypothesis is
   harmless in EHK's geometric-gonality form: after a finite extension k'/k with X(k') ≠ ∅, points of degree ≤ d
   over k have degree ≤ d over k', Frey gives k'-gonality ≤ 2d, hence geometric gonality ≤ 2d. Clark's Thm 5
   removes the hypothesis outright for the k-gonality form.
4. **EHK cite the wrong Faltings paper for Frey's input** [inference]: EHK say Frey uses "the main theorem of
   Faltings on rational points of abelian varieties [24]", and their [24] is the 1983 Invent. Math. paper; the
   relevant theorem is Faltings, Diophantine approximation on abelian varieties, Ann. of Math. 133 (1991)
   (their [25]; zbMATH review of Frey describes "a recent theorem of Faltings, corroborating a conjecture of
   S. Lang"). Cite Faltings 1991 for the Frey step, not 1983.
5. **Colliot-Thélène–Skorobogatov pinpoint.** The Betti/ℓ-adic cycle-class compatibility sentence is in §1.1 on
   **p. 7** of arXiv v2 (p. 6 ends with the reduction to Betti cohomology via Prop. 1.1). The arXiv title
   "Sur le groupe de Brauer transcendant" differs from the published title "Descente galoisienne sur le groupe
   de Brauer", J. reine angew. Math. 682 (2013) 141–165. [inference] They are the same paper: the Crossref
   abstract of the Crelle article is identical to the arXiv abstract. Published page numbers were not seen.
6. **Herfurtner "§7" does not exist in the published paper.** The published version (Math. Ann. 291 (1991)
   319–342, GDZ scan) has Table 1 (p. 322), Table 2, Table 3 (Weierstrass models), Theorem 5 and Corollary 6,
   and sections numbered 1–3 (e.g. "2. Determination of all possible fibre combinations", "3. Calculation of
   the polynomials G2, G3, ∆"). An OCR search found no section 7 and no display numbered (7). The MPIM preprint
   numbers the same results Theorem 6 / Corollary 7. If the manuscript means "Corollary 7", that numbering
   belongs to the **preprint**; the published numbering is Corollary 6.
7. **Ellenberg–Hall–Kowalski year.** The published version is Duke Math. J. 161 (2012), no. 7, 1233–1275
   (Crossref and arXiv journal-ref agree).
8. **Cadoret–Tamagawa II cites Frey with a wrong title and pages** ("points of finite degree", pp. 79–85).
   Crossref and zbMATH give "...points of fixed degree", pp. 79–83. Use the latter.
9. **Kerr–Tayou is now published**: J. Inst. Math. Jussieu 25 (2026), no. 4, 1977–1995,
   doi:10.1017/S1474748026101728. Only the arXiv v2 was read.
10. **Rouse–Sutherland–Zureick-Brown**: the cached text is arXiv v6 (20 Jan 2025). The published version is
    Forum Math. Sigma 10 (2022) e62. The §4 wording below is from v6. It was not compared with the journal.

---

## 1. Dvornicich–Zannier

- Citation: Roberto Dvornicich and Umberto Zannier, "Local-global divisibility of rational points in some
  commutative algebraic groups", Bull. Soc. Math. France 129 (2001), no. 3, 317–338. doi:10.24033/bsmf.2399.
  Source: the paper's first page ("Bull. Soc. math. France 129 (3), 2001, p. 317–338") and Crossref.
- Pinpoint: §2, p. 321. The Definition (unnumbered) and Proposition 2.1.
- Definition (verbatim): "Let Γ be a group and let M be a Γ-module. We say that a cocycle [c] = [{Z_γ}] ∈
  H^1(Γ, M) satisfies the local conditions if there exist W_γ ∈ M such that Z_γ = (γ − 1)W_γ for all γ ∈ Γ. We
  denote by H^1_loc(Γ, M) the subgroup of such cocycles. Equivalently, H^1_loc(Γ, M) is the intersection of the
  kernels of the restriction maps H^1(Γ, M) → H^1(C, M) as C varies over all cyclic subgroups of Γ."
- Proposition 2.1 (verbatim, p. 321): "Assume that H^1_loc(Gal(K/k), A[q]) = 0. Let P ∈ A(k) be a rational
  point with the following property: for all but finitely many primes v of k, there exists D_v ∈ A(k_v) such
  that P = qD_v. Then there exists D ∈ A(k) such that P = qD." Setup: A is a commutative algebraic group over a
  number field k, q = p^e, and K = k(A[q]). The authors say it "can be obtained from rather well-known arguments
  (see for instance [6, Lemma 1.1 (ii)])", where [6] is Sansuc, "Groupe de Brauer et arithmétique des groupes
  linéaires".
- Remark 2.2 (p. 321) gives a partial converse: if H^1(Gal(K/k), A(K)) = 0 but H^1_loc(Gal(K/k), A[q]) ≠ 0,
  the local-global question has a negative answer for some P. (The "≠" is lost in the text extraction. The
  reading follows from the next sentence, "the non-vanishing of H^1_loc ...".)
- Motivation, p. 320–321: the cocycle σ ↦ Z_σ, defined by σ(D) = D + Z_σ for a q-th root D of P, satisfies
  Z_σ = (σ − 1)W_σ for every σ, by Čebotarev.
- Fixed-point / affine-action reformulation: **not stated.** A search of the full extracted text for
  "fixed"/"fixe"/"affine" found only an unrelated use of "affine space" (p. 318). [inference] The condition
  Z_σ = (σ−1)W_σ amounts to the affine action x ↦ σx + Z_σ having a fixed point for each σ (equivalently,
  for each cyclic subgroup). That reformulation is the auditor's, not DZ's.
- Read depth: **partial**: abstract, §1 pp. 317–320, §2 pp. 320–322 (Definition, Prop. 2.1, Rem. 2.2, proof
  opening). Version: published (Numdam scan with text layer).
- Access: cache key `10.24033/bsmf.2399` (added this session), sha256
  21a7058b0005f168f255edd335ece0db4d3bc6a1722bd1c1a9fbba44b6ce7210.

## 2. Cadoret–Tamagawa, uniform open image theorem I and II

**Part I.**
- Citation: Anna Cadoret and Akio Tamagawa, "A uniform open image theorem for ℓ-adic representations, I", Duke
  Math. J. 161 (2012), no. 13, 2605–2634, doi:10.1215/00127094-1812954 (Crossref).
- Pinpoint: Theorem 1.1 (p. 2 of the author preprint). "Assume that k is a field finitely generated over Q, that
  X is smooth of dimension 1 and that ρ : π1(X) → GL_m(Z_ℓ) is a GSRP representation. Then the set X_ρ of all
  x ∈ X(k) such that G_x is not open in G is finite and there exists an integer B_ρ ≥ 1 such that
  [G : G_x] ≤ B_ρ, x ∈ X(k) \ X_ρ." Here X is a smooth, separated, geometrically connected curve over k, and
  GSRP means "geometrically strictly rationally perfect": every open subgroup of ρ(π1(X_k̄)) has finite
  abelianization (abstract). G = ρ(π1(X)) and G_x = ρ∘x(Γ_k).
- Method: **genus**. Theorem 3.4 states that for H ⊂ G^geo closed and not open, the genus g_{H G^geo(n)} → ∞,
  combined with Mordell (Faltings) ("Mordell's conjecture (Faltings' theorem) is one of the key ingredients").
- Read depth: **partial**: abstract, §1, statement of §3.3 Thm 3.4. Version: author preprint (uoi1_4.pdf); the
  published version was not seen.
- Access: cache key `10.1215/00127094-1812954`, sha256
  6745287806d62cc66c75f844823b29a5b518ea1cd3dbaea7b48ce687b6f3af44.

**Part II.**
- Citation: Anna Cadoret and Akio Tamagawa, "A uniform open image theorem for ℓ-adic representations, II", Duke
  Math. J. 162 (2013), no. 12, 2301–2344, doi:10.1215/00127094-2323013 (Crossref).
- Pinpoint: Theorem 1.1 (p. 2 of the preprint). "Assume that k is a field finitely generated over Q, that X is
  a k-curve and that ρ : π1(X) → GL_m(Z_ℓ) is a GSRP representation. Then, for any integer d ≥ 1 the set
  X_{ρ,d} of all x ∈ X^{cl,≤d} such that G_x is not open in G is finite and there exists an integer
  B_{ρ,d} ≥ 1 such that [G : G_x] ≤ B_{ρ,d}, x ∈ X^{cl,≤d} \ X_{ρ,d}." Here X^{cl,≤d} = {closed x with
  [κ(x):k] ≤ d}, and a "k-curve" is smooth, separated, of dimension 1.
- Theorem 1.3 (unconditional variant): for any ℓ-adic ρ and any d, the set of x ∈ X^{cl,≤d} with G_x closed of
  codimension ≥ 3 in G is finite.
- Method: **gonality** replaces genus. The gonality γ_{X_n} of the tower of covers → ∞, and the paper quotes
  Theorem 1.2 ("corollary (see [Fr94]) of Lang's conjecture [F91]"): for k finitely generated over Q and X a
  smooth proper geometrically connected curve of **k-gonality** γ, X^{cl,≤d} is finite for 1 ≤ d ≤ ⌊(γ−1)/2⌋.
  The bracket is garbled in the text extraction; the reading is "d ≤ [(γ−1)/2]", i.e. 2d < γ.
- Read depth: **partial**: abstract, §1. Version: author preprint (uoi2_4.pdf).
- Access: cache key `10.1215/00127094-2323013`, sha256
  17a52c594cb38143c5a5e1e5b0cd66a6b31650339443106e81f145b28012cbe2.

## 3. Cadoret, specialization of algebraic cycles

- Identified with confidence: Anna Cadoret, "Representations of étale fundamental groups and specialization of
  algebraic cycles", Contemporary Mathematics 767 (2021), 181–200, doi:10.1090/conm/767/15406 (Crossref gives
  the series, pages and year; the volume number is from the DOI; the volume title was not retrieved).
- Content (abstract, verbatim): "We describe an elementary method to study the locus where a finite family of
  linearly independent 1-cohomology classes for the étale fundamental group remains linearly independent under
  specialization. We illustrate this method with the study of the injectivity of the specialization morphism on
  the second graded piece of the ℓ-adic Abel-Jacobi filtration on Chow groups ...".
- Pinpoints (preprint numbering):
  - Fact 2.5.2 (p. 6) collects the inputs: [CT12], [CT13] (the two papers above) for p = 0, [EHK12], [CT16b].
  - Theorem 2.6 "(Structure of S^0(V, E))" (p. 7): (2.6.1.2) if each V_ℓ satisfies (P) "Π-Lie-perfect" and
    (I) "no Π-Lie-coinvariants", then for every family of finitely generated E_ℓ ⊂ H^1(Π, V_ℓ), and with
    p = 0, for every d ≥ 1 the set ∩_ℓ S^0(V, E)^{c,≤d} is finite. Here S^0(V, E) is the set of closed points s
    where res_s restricted to E is injective, and S is a curve over a field finitely generated over its prime
    field.
  - Corollary 4.4 (4.4.2) applies this to the specialization of Gr^{i,1}.
- Read depth: **partial**: abstract, §1, §2.5–2.6, statement of Cor. 4.4. Version: author preprint
  (Specialisation.pdf). The published theorem numbering was not checked against the AMS version.
- Access: cache key `10.1090/conm/767/15406`, sha256
  6d772d8d4bef171dcb51510f058310b883f1a50f26a0f7794252032afa0e1af9.

## 4. Hain–Matsumoto

- Citation: Richard Hain and Makoto Matsumoto, "Galois actions on fundamental groups of curves and the cycle
  C − C^−", J. Inst. Math. Jussieu 4 (2005), no. 3, 363–403, doi:10.1017/S1474748005000095 (Crossref).
  Preprint arXiv:math/0306037v1 (2 Jun 2003; no journal-ref on arXiv).
- Setting (§1): K is a field of characteristic 0, C a smooth geometrically connected projective curve of genus
  g ≥ 3, ξ ∈ C(K). µ(C, ξ) ∈ H^1(G_K, H^{2g−3}_ét(Jac C ⊗ K̄, Z_ℓ(g−1))) is the ℓ-adic Abel–Jacobi class of
  C_ξ − C_ξ^−. ν(C) is the image of µ(C, ξ) in H^1(G_K, L/H), where L = (Λ^3 H)(−1). ν(C) is independent of ξ
  and "is defined, even when C has no K-rational point".
- Theorem 1 (p. 3, arXiv): if the ℓ-adic cyclotomic character has infinite image, the following are equivalent:
  (i) the Zariski closure of im ρ_{C,ξ} contains im θ_{C,ξ}; (ii) the same for the level-2 quotient;
  (iii) ρ^1_C : G_K → GSp(H_{Q_ℓ}) is Zariski dense and both κ(C, ξ) ∈ H^1(G_K, H) and ν(C) ∈ H^1(G_K, L/H)
  have infinite order.
- Theorem 2 (unpointed): the same with (iii) "ρ^1_C Zariski dense and ν(C) of infinite order".
- Theorem 3 (ℓ-adic Harris–Pulte): µ(C, ξ) = m(C, ξ) ∈ H^1(G_K, L) for g ≥ 3.
- Remark 1.1:
  - (c) Matsumoto–Tamagawa imply that infinitely many genus-g curves over a number field satisfy (i), so
    κ and ν have infinite order for them.
  - (d) "one can use any homologically trivial cycle ... whose normal function is a non-zero multiple of that
    of C − C^−", e.g. Gross–Schoen, whose class is 3ν(C).
  - (e) the theorem "does not hold in genus 2".
- Read depth: **partial**: §1 (pp. 1–4), Theorem 7.5 statement. Version: arXiv v1. The published version was
  not read.
- Access: cache key `arXiv:math/0306037`, sha256
  590d6fddaf48b9b6deb931930c7ad3ac081b03366dd5aa8355273de34a25b089.

## 5. arXiv:2406.19366

- Citation: Matt Kerr and Salim Tayou, "On the torsion locus of the Ceresa normal function", arXiv:2406.19366v2
  (29 Oct 2024). Published J. Inst. Math. Jussieu 25 (2026), no. 4, 1977–1995, doi:10.1017/S1474748026101728
  (arXiv journal-ref and Crossref).
- Main theorem, Theorem 1.1 (verbatim): "Let g ≥ 3 and let H_g denote the hyperelliptic locus in M_g. There
  exists a finite set of subvarieties T_i of dimension ≤ 2g − 2, and a finite set of preimages of strict Shimura
  subvarieties X_j of A_g, such that if U is the complement of (∪_i T_i) ∪ (∪_j X_j) ∪ H_g in M_g, then the locus
  in U(C) where ν is torsion is a countable set of points. Moreover, any positive dimensional component of the
  torsion locus of ν with Mumford-Tate group GSp_2g is defined over Q̄." Here ν is the Ceresa normal function
  over M_g.
- They note an independent result by Hain [Hai24] and Gao–Zhang [GZ24, Thm 1.3]. The abstract says the
  positive-dimensional torsion locus is not Zariski dense when g ≥ 3.
- Read depth: **partial**: abstract, §1 through Remark 1.2. Version: arXiv v2. The journal version was not read.
- Access: cache key `arXiv:2406.19366`, sha256
  d667b8eae40709dfd690d89dbb2b56765d6dd0a7f1e7a5124ccb9b73a5835516.

## 6. Ellenberg–Hall–Kowalski

- Citation: Jordan S. Ellenberg, Chris Hall and Emmanuel Kowalski, "Expander graphs, gonality, and variation of
  Galois representations", Duke Math. J. 161 (2012), no. 7, 1233–1275, doi:10.1215/00127094-1593272 (Crossref;
  arXiv journal-ref agrees). arXiv:1008.3675v4 (28 Sep 2011).
- Theorem 9 (p. 7 of arXiv v4, verbatim): "Theorem 9 (Faltings, Frey). Let k be a number field, and let X/k be a
  smooth geometrically connected algebraic curve. For any positive integer d such that γ(X) > 2d, the set
  ∪_{[k1:k]=d} X(k1) is finite, i.e., there are only finitely many points of X defined over an extension of k of
  degree at most d."
  - γ(X) is the **geometric** gonality: "the minimal degree of a dominant morphism from X_C to P^1_C" (p. 6).
  - **No rational point is assumed.**
  - The displayed union is indexed by "[k1:k]=d", while the gloss says "at most d" (an internal inconsistency
    in the statement; the gloss is the intended one).
  - Attribution: "This is Proposition 2 in [27]" (Frey). Frey's proof uses "the main theorem of Faltings on
    rational points of abelian varieties [24]" (see discrepancy 4). The alternative route is
    Abramovich–Voloch [3] + Abramovich–Harris [2, Lemma 1] + Faltings.
- Read depth: **partial**: §1 (pp. 1–8), reference list. Version: arXiv v4.
- Access: cache key `arXiv:1008.3675`, sha256
  0b752f0f8011f8026baccd2e4437a805009ca4ef7fef84db0d4d2251ebbd16bf.

## 7. Frey 1994

- Citation: Gerhard Frey, "Curves with infinitely many points of fixed degree", Israel J. Math. 85 (1994),
  no. 1–3, 79–83, doi:10.1007/BF02758637 (Crossref; zbMATH Zbl 0808.14022 agrees on pages 79–83).
- Proposition 2: **not read** (Springer paywall; the fetch returned HTML).
  - zbMATH review (H. G. Zimmer): "The theorem of Faltings, corroborating a conjecture of S. Lang, implies that
    if the d-th symmetric product C^(d) of a curve C over a number field K contains infinitely many K-rational
    points, then there exists a K-rational covering π : C → P^1_K of degree ≤ 2d." The review does not mention
    a rational-point hypothesis.
  - Clark, arXiv:math/0510239v2, Thm 5 and proof (p. 3–4): "This is a small variation on a result of Frey
    [7, Prop. 2] ... In the original version, instead of S_n(C) there appears the set C^(d)(K) of points of degree
    less than or equal to d. However, there also appears the extra hypothesis that there exists P0 ∈ C(K), which
    must be removed for our applications. The existence of P0 is used to define a map from the d-fold symmetric
    product C^(d) to the Jacobian". Clark's Thm 5: for a curve C over a number field, if the set of points of
    degree dividing n is infinite, then the K-gonality d_K(C) ≤ 2n.
  - Cornelissen–Kato–Kool (arXiv:1211.2681v3, Remark 10.2): "proven ... under the assumption that X has a
    K-rational point (similar to a hypothesis of Frey), but Clark has shown that this hypothesis is unnecessary,
    cf. [18], Theorem 5."
  - Viray–Vogt (arXiv:2406.14353v3, Cor. 5.2.2) state "If d ∈ δ_AV(C/k), then gon(C) ≤ 2d" citing [AH91, Fre94].
- Read depth: **review only** (zbMATH, Zimmer) + **secondary only** (Clark Thm 5 proof, partial read; CKK
  Rem. 10.2, partial read). Frey's exact wording and hypotheses are unverified against the paper.
- Access: Clark cached `arXiv:math/0510239`, sha256
  891b67be156b2f63d82babf8227061ec3a25c01e687cdd0982e77650b8c1e9ce; CKK `arXiv:1211.2681`, sha256
  201942081b0c9b46832a9589bb912ac4bea1b6728858056c2ae0d208a65b00c2; Viray–Vogt `arXiv:2406.14353`, sha256
  312c8f4bea3d91640a011504c57904f6cd2aa8959736de27a9d5c4b47f7bdbd4; Xarles arXiv:1201.2567 (Thm 6.2 states
  Frey's criterion with K-gonality, no rational point), sha256
  275e256d1b412b727f17bae851ecbe2950661fe7ec9a5ceda0e954c7657d8430.

## 8. Serre 1972

- Citation: Jean-Pierre Serre, "Propriétés galoisiennes des points d'ordre fini des courbes elliptiques",
  Invent. Math. 15 (1972), no. 4, 259–331, doi:10.1007/BF01405086. The first page reads "Inventiones math. 15,
  259–331 (1972)". Crossref gives the issue and an online date of Dec 1971. **The cache key's DOI is wrong**
  (see discrepancy 2).
- Setting, p. 278: "Dans ce §, V désigne un espace vectoriel de dimension 2 sur le corps F_p".
- §2.4, Prop. 15 (p. 280): "Soit G un sous-groupe de GL(V) d'ordre divisible par p. Alors, ou bien G contient
  SL(V), ou bien G est contenu dans un sous-groupe de Borel de GL(V)."
- §2.5 "Sous-groupes finis exceptionnels de PGL_2(k)", Prop. 16 (p. 281): k is any commutative field. "Soit H
  un sous-groupe fini de PGL_2(k) d'ordre premier à la caractéristique car.k de k. On suppose que H n'est ni
  cyclique ni diédral. Alors H est isomorphe à l'un des groupes A_4, S_4 et A_5. En particulier, l'ordre de H est
  12, 24 ou 60; les éléments de H sont d'ordre 1, 2, 3, 4 ou 5." Corollary: if char k = 2 or 3, every finite
  subgroup of order prime to char k is cyclic or dihedral.
- §2.6 "Sous-groupes d'ordre premier à p" (p. 282; verified against the page image): for G ⊂ GL(V) of order
  prime to p with image H in PGL(V):
  - (i) H cyclic ⇒ G is contained in a Cartan subgroup;
  - (ii) H dihedral ⇒ G is contained in the normalizer of a Cartan subgroup;
  - (iii) H ≅ A_4, S_4 or A_5, the last "possible only if p ≡ ±1 (mod 5)". Then for s ∈ G,
    u = Tr(s)^2/det(s) is 4, 0, 1, 2 or satisfies u^2 − 3u + 1 = 0.
- Also seen: §2.7 Prop. 17 (p. 282) and Prop. 18 (p. 283).
- Read depth: **partial**: pp. 278–283 (§2.1 opening, §2.3 end, §2.4–2.7). Tesseract OCR (fra). The p. 282 and
  p. 280–281 statements were checked; p. 282 was verified against the page image, and pp. 280–281 are OCR only
  (A_4/S_4/A_5 rendered by OCR as "A,, S, et Us", read from context). Version: published scan (Collège de France
  copy).
- Access: cache key `10.1007/BF01405076` (wrong DOI as key), sha256
  93970ed93730194af8bed0f1f59d29cbed061d20f34f4bcffc079ad8aedf01d5.

## 9. arXiv:1402.3498 (Rebolledo–Wuthrich, not Baran)

- Citation: Marusia Rebolledo and Christian Wuthrich, "A moduli interpretation for the non-split Cartan modular
  curve", Glasgow Math. J. 60 (2018), no. 2, 411–434, doi:10.1017/S0017089517000180 (Crossref). arXiv:1402.3498v2
  (23 Mar 2017). arXiv carries no journal-ref; the match was made by title and authors.
- Setting: p an odd prime ("Let p be an odd prime", p. 1). Some elliptic-point computations assume p > 3
  (around p. 7–8).
- Prop. 13 (p. 10): "The genera of X_nsp and X_nsp^+ are
  g(X_nsp) = (1/12)(p^2 − 7p + 11 + 3(−1/p) + 4(−3/p)) and
  g(X_nsp^+) = (1/24)(p^2 − 10p + 23 + 6(−1/p) + 4(−3/p))."
  Derived by the authors from the Riemann–Hurwitz count g(X_H) = 1 + d/12 − e2/4 − e3/3 − e∞/2. The authors
  note these are "the well-known formulae, as for instance in Appendix A.5 to [Ser97], [Bar10] or [Che98]".
- After Prop. 13: "With the same method, one can compute the genus of other modular curves, for instance X_0 and
  X_sp^+. The classical results (see for instance [Shi94] and [Che98]) for their genus are
  g(X_sp^+) = (1/24)(p^2 − 8p + 11 − 4(−3/p)) and g(X_0) = (1/12)(p − 6 − 3(−1/p) − 4(−3/p))."
  - Sources Rebolledo–Wuthrich cite:
    - [Shi94] G. Shimura, Introduction to the arithmetic theory of automorphic functions, Publ. Math. Soc. Japan
      11, Princeton Univ. Press, 1994 (reprint of the 1971 original).
    - [Che98] Imin Chen, "The Jacobians of non-split Cartan modular curves", Proc. London Math. Soc. (3) 77
      (1998), no. 1, 1–38.
    - [Bar10] B. Baran, J. Number Theory 130 (2010), no. 12, 2753–2772.
    - [Ser97] Serre, Lectures on the Mordell–Weil theorem, 3rd ed., Vieweg 1997.
  - [inference] Sanity checks pass: g(X_0(11)) = 1 and g(X_0(13)) = 0.
- Read depth: **partial**: abstract, §1 intro, p. 10 (genus subsection, layout re-extraction), reference list.
  Version: arXiv v2. The Glasgow version was not read.
- Access: cache key `arXiv:1402.3498`, sha256
  10cee9475c4fc778526ef1d0c11bb8e73647b2305eb7897d7613ee7ca545eaed. The cache title is correct; only the
  request's attribution to Baran is wrong.

## 10. Herfurtner

- Citation: Stephan Herfurtner, "Elliptic surfaces with four singular fibres", Math. Ann. 291 (1991), 319–342,
  doi:10.1007/BF01445211.
  - The first page of the scan reads "Math. Ann. 291, 319–342 (1991)".
  - Crossref gives issue 1. A web-search summary reported that EuDML gives issue 2; that was not checked
    directly, so leave the issue out.
  - The preprint is MPI/90-28 (MPIM Bonn 1990).
- Table 1 (p. 322, verified against the page image). For each Kodaira fibre type (I_0, I_n, II, III, IV, I_0*,
  I_n*, II*, III*, IV*) it lists:
  - the Euler number;
  - the monodromy matrix in normal form A (P^n, S, J, S^2, −Id, −P^n, ...) and the conjugate form TAT^{−1} with
    T = [a b; c d] ∈ SL(2,Z);
  - the orders of zeros ν(g2), ν(g3), ν(∆);
  - the value of J at the point;
  - the signature data τ(F), φ(F).
- Main results: Theorem 5 (p. 325) classifies minimal elliptic surfaces over P^1 with section, nonconstant
  J-invariant and four singular fibres, at most one in T^−, up to permutation and "moving the asterisk", as the
  combinations in Table 3. Corollary 6 says all such surfaces come from Table 3 by asterisking pairs of fibres
  or moving the asterisk. Table 3 (pp. 333–341) gives Weierstrass models G2, G3, J and cross ratios.
- "§7 relation": **not found** (see discrepancy 6). Possibly the preprint's "Corollary 7" (= published
  Corollary 6) is meant. [inference]
- Read depth: **partial**: published pp. 319–326 read via OCR, with Table 1 (p. 322) and p. 323 verified
  against the page images; the rest OCR-searched only. MPIM preprint: intro and Theorem 6 / Corollary 7 (poor
  OCR).
- Access:
  - Published scan: cache key `url:gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0291/LOG_0031.pdf` (added
    this session), sha256 2b6220820a3243aa775fe953fb8f30bb335992a97c14363a408539d081b75457.
  - Preprint: cache key `10.1007/BF01445211` (holds the MPIM preprint, not the published bytes), sha256
    31ca1ba95de600b26f174b016ba5963090a6a6031a24c9c0791204e8944dc814.

## 11. Colliot-Thélène–Skorobogatov

- Citation (published): Jean-Louis Colliot-Thélène and Alexei N. Skorobogatov, "Descente galoisienne sur le
  groupe de Brauer", J. reine angew. Math. 682 (2013), 141–165, doi:10.1515/crelle-2012-0039 (Crossref).
  arXiv:1106.6312v2 (11 Sep 2011) is titled "Sur le groupe de Brauer transcendant"; it has no arXiv journal-ref.
  The identification rests on the identical abstract. [inference]
- Pinpoint: §1.1 "Cycles algébriques" (pp. 3–7, arXiv v2). The passage at the bottom of p. 6 and the top of p. 7
  (verbatim): "Le théorème de comparaison entre la cohomologie étale et la cohomologie de Betti ([18, XI, XVI],
  voir aussi [12, Thm. III.3.12]) donne des isomorphismes naturels H^{2i}_ét(X̃_C, Q_ℓ(i)) = H^{2i}_Betti(X̃_C(C),
  Q(i)) ⊗_Q Q_ℓ. Les applications classe de cycle transforment cup-produit en cohomologie en accouplement
  d'intersection sur les groupes de Chow. Partant de cela, on peut montrer que l'application classe de cycle en
  cohomologie de Betti et l'application classe de cycle en cohomologie ℓ-adique sont compatibles avec ces
  isomorphismes. Une esquisse de démonstration est donnée dans [3, p. 21]. J. Riou nous a montré comment une
  preuve formelle se déduit de l'énoncé d'unicité pour les applications classe de cycle que l'on trouve dans
  [17, Prop. 1.2]."
  - The comparison sentences begin on **p. 7** (p. 6 ends with Prop. 1.1 applied to Betti cohomology).
  - Their references: [18] SGA 4; [12] Milne, Étale cohomology, 1980; [3] Deligne (notes by Milne), Hodge cycles
    on abelian varieties, LNM 900, 1982; [17] J. Riou, Realization functors, notes (IHÉS summer school).
- Read depth: **partial**: §1 preamble and §1.1 (pp. 3–7). Version: arXiv v2. Published pages unknown.
- Access: cache key `arXiv:1106.6312`, sha256
  54839133e22bcc3e70ffca277d5ddda0ecfba09d64b08f313983dbee46a49af3.

## 12. SGA 4, Exp. XVI and XVIII

- Standard entry (zbMATH Zbl 0245.00002): "Séminaire de géométrie algébrique du Bois-Marie 1963–1964. Théorie
  des topos et cohomologie étale des schémas (SGA 4). Un séminaire dirigé par M. Artin, A. Grothendieck,
  J. L. Verdier. Avec la collaboration de P. Deligne, B. Saint-Donat. Tome 3. Exposés IX à XIX", Lecture Notes
  in Mathematics 305, Springer-Verlag, Berlin–Heidelberg–New York, 1973, vi+640 pp.
  - Crossref book doi:10.1007/BFb0070714, ISBN 978-3-540-06118-2.
  - Chapter DOIs (Crossref): Exp. XVI, M. Artin, "Théorème de changement de base par un morphisme lisse, et
    applications", pp. 206–249, doi:10.1007/BFb0070722. Exp. XVIII, P. Deligne, "La formule de dualité
    globale", pp. 481–587, doi:10.1007/BFb0070724.
- Numbering (re-edition, version 71766d9, 2024-07-30). All four numbers are confirmed.
  - **XVI Cor. 1.6** (margin p. 211–212): for an extension K/k of separably closed fields and a scheme X,
    H^q(X, F) → H^q(X_K, F_K) is bijective for q = 0 (sheaves of sets), q ≤ 1 (ind-L-groups), all q (abelian
    L-torsion), where L = P − {p}, p = char k.
  - **XVI Thm 4.1** (margin pp. 232–234), the comparison theorem: for f : X → S of finite type between schemes
    locally of finite type over C, with F a sheaf of sets (resp. ind-finite groups, resp. abelian torsion), and
    either (i) f proper or (ii) F constructible, the base change maps ε^*(R^q f_et* F) → R^q f_cl* ε^*F are
    bijective for q = 0 (resp. q = 0, 1, resp. all q ≥ 0).
  - **XVIII Thm 2.9** (margin pp. 553–554): existence and uniqueness of the trace morphism
    Tr_f : R^{2d} f_! f^* F(d) → F for compactifiable f satisfying (∗)_d, with conditions (Var 1)–(Var 3...).
  - **XVIII Thm 3.2.5** "(Dualité de Poincaré)" (margin pp. 585–586): for f smooth compactifiable, n invertible
    on S, and 𝒜 with n𝒜 = 0, Rf_! : D(X, f^*𝒜) → D(S, 𝒜) has right adjoint K ↦ f^*K(d)[2d], with adjunction
    map Tr_f.
  - [inference] The re-edition margin numbers match the LNM 305 pagination; they fall within the Crossref chapter
    ranges.
- Read depth: **partial**: the statements named above. Version: Forgogozo re-edition, not the 1973 print.
- Access: `url:www.normalesup.org/~forgogozo/SGA4/16/16.pdf`, sha256
  d93c3cee9212b35a031559fdf2b9556f96678522791fa7ca836710fc921af96a;
  `url:www.normalesup.org/~forgogozo/SGA4/18/18.pdf`, sha256
  458851856ba253e0a6047adb15da13a9124c9fe2ac922b214f2ac8c27b7abbc5.

## 13. Bosch–Lütkebohmert–Raynaud, Néron Models

- Citation: Siegfried Bosch, Werner Lütkebohmert and Michel Raynaud, Néron Models, Ergebnisse der Mathematik und
  ihrer Grenzgebiete (3) 21, Springer-Verlag, Berlin, 1990. ISBN 3-540-50587-3. doi:10.1007/978-3-642-51438-8.
  Series, volume, ISBN and © 1990 are read from the scanned front matter.
- §1.2 "Néron Models", Proposition 8, p. 15 (confirmed): "Let X be an abelian scheme over S. Then X is a Néron
  model of its generic fibre X_K." Setting in §1.2 (p. 12): "let S be a Dedekind scheme with ring of rational
  functions K". The proof uses the valuative criterion and Weil's extension theorem (4.4/1).
- Read depth: **partial**: pp. 12–15 (OCR of the scan). Version: published 1990 scan (neron1 file, front matter
  through §2.2 only).
- Access: cache key `10.1007/978-3-642-51438-8`, sha256
  32baed54631829b55af3c9e883db41cbde8820fcd1e75cfaccd75584be7149b6. The cached text is empty; OCR was done
  this session.

## 14. Castelnuovo–Severi inequality (Stichtenoth)

- Book data (zbMATH): Henning Stichtenoth, Algebraic function fields and codes, 2nd ed., Graduate Texts in
  Mathematics 254, Springer, Berlin, 2009, xiii+355 pp., ISBN 978-3-540-76877-7 (Zbl 1155.14022). 1st ed.:
  Universitext, Springer 1993 (Zbl 0816.14011).
- Theorem 3.11.3: **not read.** Two independent secondary citations give the number 3.11.3 and the inequality:
  - Zhuang, arXiv:2609.03050v2 §3: "If F1, F2 ⊂ L, if L = F1F2, and if dj = [L : Fj], then g(L) ≤ d1 g(F1) +
    d2 g(F2) + (d1 − 1)(d2 − 1). See [2, Theorem 3.11.3]", where [2] is the 2nd ed. 2009.
  - Neftin–Zieve, arXiv:2403.17167v1 §8: "[57, Theorem 3.11.3]", where [57] is the **1993** Universitext
    edition. They give "g_Z ≤ n1 g_Z1 + n2 g_Z2 + (n1 − 1)(n2 − 1)" for a minimal common covering.
  - [inference] The two citations to different editions agree on the number 3.11.3.
  - The book's exact hypotheses (e.g. the same full constant field K for F1, F2, F) are unverified.
- Read depth: **secondary only** (both secondary works: partial, the named sections).
- Access: arXiv:2609.03050 sha256 8c24ba03311be0529be0806e543557a259a0a50e70a493e11617fd5dbcc65116;
  arXiv:2403.17167 sha256 835504348d673fd5f5b386fe61b6603789170274a2225bd63e25155aa0e30185.

## 15. Hurwitz bound

- Primary verified: A. Hurwitz, "Ueber algebraische Gebilde mit eindeutigen Transformationen in sich", Math. Ann.
  41 (1893), 403–442, doi:10.1007/BF01443420.
  - GDZ gives "Jahr: 1893"; Crossref gives vol 41, no. 3, pp. 403–442 and an online date of 1892-09.
  - Pinpoint p. 404 (verified against the page image): "Es ergiebt sich nämlich, dass eine Riemann'sche Fläche
    vom Geschlecht p > 1 nicht mehr als 84(p − 1) eindeutige Transformationen in sich besitzen kann." The same
    page states the Riemann–Hurwitz relation 2p − 2 = W + r(2π − 2).
  - This is an overview statement in the introduction; the proof is in the second Abschnitt, which was not read.
    The setting is Riemann surfaces, i.e. complex curves (characteristic 0).
- Hartshorne Exercise IV.2.5 and Farkas–Kra: **not consulted** (no accessible copy); no depth claimed.
- Read depth (Hurwitz): **partial**: pp. 403–404.
- Access: cache key `10.1007/BF01443420` (added), sha256
  e492a5a2c7aa272ab9edc378f13910c07baecbc8fc30c22f2598daadcf3611cd.

## 16. Rouse–Sutherland–Zureick-Brown

- Citation: Jeremy Rouse, Andrew V. Sutherland and David Zureick-Brown (appendix with John Voight), "ℓ-adic
  images of Galois for elliptic curves over Q", Forum Math. Sigma 10 (2022), Paper No. e62,
  doi:10.1017/fms.2022.38 (arXiv journal-ref and Crossref).
- §4 "Bookkeeping", first paragraph (p. 12 of arXiv v6, verbatim): "By [Maz78], [Ser81, Section 8.4], and
  [BP11], if ℓ ≥ 17 and ρ_{E,ℓ} is not surjective, then either ℓ = 17 or 37 and j(E) is listed in Table 1, or
  the image ρ_{E,ℓ}(G_Q) is a subgroup of N_ns(ℓ). In the latter case, for ℓ ≡ 1 (mod 3) the image must be equal
  to N_ns(ℓ) (not a proper subgroup), and for ℓ ≡ 2 (mod 3) the image is either N_ns(ℓ) or the index-3 subgroup
  G := ⟨a^3 : a ∈ C_ns(ℓ)⟩ ∪ (1 0; 0 −1)·⟨a^3 : a ∈ C_ns(ℓ)⟩, by [Zyw15a, Proposition 1.13]. Recent work by le Fourn
  and Lemos [LFL21, Theorem 1.2] shows that if ℓ > 1.4 × 10^7 then ρ_{E,ℓ}(G_Q) cannot be a proper subgroup of
  N_ns(ℓ)."
- Read depth: **partial**: §4 opening. Version: arXiv v6 (20 Jan 2025), not the journal.
- Access: cache key `arXiv:2106.11141`, sha256
  7b1ada8521a3a2d4be3b9ab88bc0badd9f8e5561d114722364f0ae2b8453927a.

## 17. Genus formulas for X_0(ℓ) and X_sp^+(ℓ)

- Verified only as quoted by Rebolledo–Wuthrich (item 9), p. 10:
  - g(X_0) = (1/12)(p − 6 − 3(−1/p) − 4(−3/p));
  - g(X_sp^+) = (1/24)(p^2 − 8p + 11 − 4(−3/p)), for p an odd prime;
  - attributed to Shimura 1971/1994 and Chen 1998.
- Shimura's book (Prop. 1.40) and Chen 1998: **not consulted.**
- Read depth: **secondary only** (Rebolledo–Wuthrich, partial, p. 10).
- Recommendation [inference]: cite Shimura for X_0 and Chen 1998 for X_sp^+ only after checking them, or cite
  Rebolledo–Wuthrich (Glasgow 2018, §3 genus subsection) as the verified location.

## 18. Jannsen

- Citation: Uwe Jannsen, "Continuous étale cohomology", Math. Ann. 280 (1988), no. 2, 207–245,
  doi:10.1007/BF01456052. The first page (OCR) reads "Math. Ann. 280, 207–245 (1988)"; Crossref gives issue 2.
- Read depth: **partial** (first page only; bibliographic confirmation).
- Access: cache key `10.1007/BF01456052`, sha256
  1123432fd3fb8dff8296949ebcb86dcac884374bc4507c368a7a6074be84bad1.

## 19. Faltings 1983

- Citation: G. Faltings, "Endlichkeitssätze für abelsche Varietäten über Zahlkörpern", Invent. Math. 73 (1983),
  no. 3, 349–366, doi:10.1007/BF01388432 (Crossref; zbMATH Zbl 0588.14026 gives vol. 73, pp. 349–366, 1983).
- Read depth: **abstract/metadata only** (Crossref, zbMATH).
- See discrepancy 4: for Frey's input, Faltings, Ann. of Math. 133 (1991) 549–576 is the relevant paper. Those
  data are as listed in EHK's reference [25] (secondary; not independently checked).

## 20. Serre 1981

- Citation: Jean-Pierre Serre, "Quelques applications du théorème de densité de Chebotarev", Publ. Math. IHÉS 54
  (1981), 123–201, doi:10.1007/BF02698692. The Numdam cover reads "Publications mathématiques de l'I.H.É.S.,
  tome 54 (1981), p. 123-201"; Crossref agrees.
- Pinpoint: §2 "Formes effectives du théorème de Chebotarev", §2.1 "Le théorème de Chebotarev", **Théorème 1**,
  p. 131. "Soit E/K une extension galoisienne finie de corps de nombres, et soit G = Gal(E/K) ... Soient
  maintenant C une partie de G stable par conjugaison, et S_C l'ensemble des v ∈ Σ_K − V(E/K) tels que σ_v ∈ C.
  ... Théorème 1. — L'ensemble S_C est de densité |C|/|G| dans Σ_K." V(E/K) is the set of ramified places. The
  OCR text layer garbles some symbols; they were read from context.
  - The effective forms are Théorème 2 (§2.2, unconditional), Théorème 4 (§2.4, under GRH) and Théorème 5 (§2.5).
  - RSZ cite [Ser81, Section 8.4] for the ℓ ≥ 17 input (item 16).
- Read depth: **partial**: cover page, §2.1 (p. 131), section list of §2.
- Access: cache key `10.1007/BF02698692` (added), sha256
  bfcda9821742b02801e4f1264750aebeb656141fbd53fb61b8662333e1491830.

## 21. Sutherland–Zywina

- Citation: Andrew V. Sutherland and David Zywina, "Modular curves of prime-power level with infinitely many
  rational points", Algebra Number Theory 11 (2017), no. 5, 1199–1229, doi:10.2140/ant.2017.11.1199 (Crossref;
  arXiv:1605.03988v5 journal-ref agrees).
- Main result (arXiv abstract): for open G ≤ GL_2(Ẑ) containing −I with full determinant, the authors determine
  up to conjugacy the complete list of the 248 such G of prime-power level with X_G(Q) infinite: 220 of genus 0
  and 28 of genus 1, with explicit maps to the j-line. This classifies the possible ℓ-adic images for E/Q up to
  a finite set of exceptional j-invariants.
- Read depth: **abstract/metadata only** (arXiv API abstract, Crossref).

---

## Coverage statement

- Could not access (licenses nothing; open gaps):
  - Frey 1994 full text (Springer paywall);
  - Stichtenoth 1993/2009 §3.11;
  - Hartshorne Ex. IV.2.5;
  - Farkas–Kra;
  - Shimura 1971/1994 Prop. 1.40;
  - Chen 1998;
  - Baran 2010;
  - Faltings 1983 and 1991 texts;
  - Sutherland–Zywina full text (not attempted beyond the abstract);
  - published versions of all arXiv-read items (EHK, Hain–Matsumoto, Kerr–Tayou, Colliot-Thélène–Skorobogatov,
    Rebolledo–Wuthrich, RSZ, Cadoret–Tamagawa I/II, Cadoret 2021);
  - MathSciNet: NOT COVERED.
- Searched and found nothing:
  - an affine-action / fixed-point formulation in Dvornicich–Zannier (full extracted text searched for
    "fixed"/"fixe"/"affine");
  - a §7 or equation (7) in published Herfurtner (OCR of all 24 pages; OCR may miss equation labels).
- Cache additions this session:
  - 10.24033/bsmf.2399;
  - url:gdz…PPN235181684_0291/LOG_0031.pdf;
  - 10.1007/BF01443420;
  - 10.1007/BF02698692;
  - arXiv:math/0510239, arXiv:1211.2681, arXiv:1201.2567, arXiv:2406.14353, arXiv:2403.17167, arXiv:2609.03050.
- Known cache defect, not changed: key 10.1007/BF01405076 should be 10.1007/BF01405086.

## BibTeX (built only from consulted data; fields not consulted are omitted)

```bibtex
@article{DvornicichZannier2001,
  author  = {Dvornicich, Roberto and Zannier, Umberto},
  title   = {Local-global divisibility of rational points in some commutative algebraic groups},
  journal = {Bull. Soc. Math. France}, volume = {129}, number = {3}, year = {2001},
  pages   = {317--338}, doi = {10.24033/bsmf.2399}}

@article{CadoretTamagawa2012,
  author  = {Cadoret, Anna and Tamagawa, Akio},
  title   = {A uniform open image theorem for {$\ell$}-adic representations, {I}},
  journal = {Duke Math. J.}, volume = {161}, number = {13}, year = {2012},
  pages   = {2605--2634}, doi = {10.1215/00127094-1812954}}

@article{CadoretTamagawa2013,
  author  = {Cadoret, Anna and Tamagawa, Akio},
  title   = {A uniform open image theorem for {$\ell$}-adic representations, {II}},
  journal = {Duke Math. J.}, volume = {162}, number = {12}, year = {2013},
  pages   = {2301--2344}, doi = {10.1215/00127094-2323013}}

@incollection{Cadoret2021,
  author    = {Cadoret, Anna},
  title     = {Representations of \'etale fundamental groups and specialization of algebraic cycles},
  booktitle = {Contemporary Mathematics}, volume = {767}, year = {2021},
  pages     = {181--200}, doi = {10.1090/conm/767/15406}}

@article{HainMatsumoto2005,
  author  = {Hain, Richard and Matsumoto, Makoto},
  title   = {Galois actions on fundamental groups of curves and the cycle {$C-C^-$}},
  journal = {J. Inst. Math. Jussieu}, volume = {4}, number = {3}, year = {2005},
  pages   = {363--403}, doi = {10.1017/S1474748005000095}, eprint = {math/0306037}}

@article{KerrTayou2026,
  author  = {Kerr, Matt and Tayou, Salim},
  title   = {On the torsion locus of the {C}eresa normal function},
  journal = {J. Inst. Math. Jussieu}, volume = {25}, number = {4}, year = {2026},
  pages   = {1977--1995}, doi = {10.1017/S1474748026101728}, eprint = {2406.19366}}

@article{EllenbergHallKowalski2012,
  author  = {Ellenberg, Jordan S. and Hall, Chris and Kowalski, Emmanuel},
  title   = {Expander graphs, gonality, and variation of {G}alois representations},
  journal = {Duke Math. J.}, volume = {161}, number = {7}, year = {2012},
  pages   = {1233--1275}, doi = {10.1215/00127094-1593272}, eprint = {1008.3675}}

@article{Frey1994,
  author  = {Frey, Gerhard},
  title   = {Curves with infinitely many points of fixed degree},
  journal = {Israel J. Math.}, volume = {85}, number = {1-3}, year = {1994},
  pages   = {79--83}, doi = {10.1007/BF02758637}}

@misc{Clark2005arXiv,
  author  = {Clark, Pete L.}, title = {On the {H}asse principle for {S}himura curves},
  year    = {2005}, eprint = {math/0510239}, archivePrefix = {arXiv},
  note    = {arXiv v2 consulted. Published data (Israel J. Math. 171 (2009) 349--365) appear only in the
             CKK reference list (secondary) and were not independently checked}}

@article{Serre1972,
  author  = {Serre, Jean-Pierre},
  title   = {Propri\'et\'es galoisiennes des points d'ordre fini des courbes elliptiques},
  journal = {Invent. Math.}, volume = {15}, number = {4}, year = {1972},
  pages   = {259--331}, doi = {10.1007/BF01405086}}

@article{RebolledoWuthrich2018,
  author  = {Rebolledo, Marusia and Wuthrich, Christian},
  title   = {A moduli interpretation for the non-split {C}artan modular curve},
  journal = {Glasgow Math. J.}, volume = {60}, number = {2}, year = {2018},
  pages   = {411--434}, doi = {10.1017/S0017089517000180}, eprint = {1402.3498}}

@article{Herfurtner1991,
  author  = {Herfurtner, Stephan},
  title   = {Elliptic surfaces with four singular fibres},
  journal = {Math. Ann.}, volume = {291}, year = {1991},
  pages   = {319--342}, doi = {10.1007/BF01445211}}

@article{ColliotTheleneSkorobogatov2013,
  author  = {Colliot-Th\'el\`ene, Jean-Louis and Skorobogatov, Alexei N.},
  title   = {Descente galoisienne sur le groupe de {B}rauer},
  journal = {J. Reine Angew. Math.}, volume = {682}, year = {2013},
  pages   = {141--165}, doi = {10.1515/crelle-2012-0039}, eprint = {1106.6312}}

@book{SGA4t3,
  title     = {S\'eminaire de G\'eom\'etrie Alg\'ebrique du Bois-Marie 1963--1964. Th\'eorie des topos et
               cohomologie \'etale des sch\'emas ({SGA} 4), Tome 3, Expos\'es {IX} \`a {XIX}},
  editor    = {Artin, M. and Grothendieck, A. and Verdier, J. L.},
  note      = {Avec la collaboration de P. Deligne, B. Saint-Donat},
  series    = {Lecture Notes in Mathematics}, volume = {305},
  publisher = {Springer-Verlag}, address = {Berlin--Heidelberg--New York}, year = {1973},
  doi       = {10.1007/BFb0070714}}

@book{BLR1990,
  author    = {Bosch, Siegfried and L\"utkebohmert, Werner and Raynaud, Michel},
  title     = {N\'eron Models},
  series    = {Ergebnisse der Mathematik und ihrer Grenzgebiete (3)}, volume = {21},
  publisher = {Springer-Verlag}, address = {Berlin}, year = {1990},
  doi       = {10.1007/978-3-642-51438-8}}

@book{Stichtenoth2009,
  author    = {Stichtenoth, Henning},
  title     = {Algebraic Function Fields and Codes}, edition = {2},
  series    = {Graduate Texts in Mathematics}, volume = {254},
  publisher = {Springer}, address = {Berlin}, year = {2009}}

@article{Hurwitz1893,
  author  = {Hurwitz, A.},
  title   = {Ueber algebraische {G}ebilde mit eindeutigen {T}ransformationen in sich},
  journal = {Math. Ann.}, volume = {41}, number = {3}, year = {1893},
  pages   = {403--442}, doi = {10.1007/BF01443420}}

@article{RSZB2022,
  author  = {Rouse, Jeremy and Sutherland, Andrew V. and Zureick-Brown, David},
  title   = {{$\ell$}-adic images of {G}alois for elliptic curves over {$\mathbb{Q}$}},
  note    = {With an appendix with John Voight},
  journal = {Forum Math. Sigma}, volume = {10}, year = {2022},
  pages   = {Paper No. e62}, doi = {10.1017/fms.2022.38}, eprint = {2106.11141}}

@article{Jannsen1988,
  author  = {Jannsen, Uwe},
  title   = {Continuous \'etale cohomology},
  journal = {Math. Ann.}, volume = {280}, number = {2}, year = {1988},
  pages   = {207--245}, doi = {10.1007/BF01456052}}

@article{Faltings1983,
  author  = {Faltings, G.},
  title   = {Endlichkeitss\"atze f\"ur abelsche {V}ariet\"aten \"uber {Z}ahlk\"orpern},
  journal = {Invent. Math.}, volume = {73}, number = {3}, year = {1983},
  pages   = {349--366}, doi = {10.1007/BF01388432}}

@article{Serre1981,
  author  = {Serre, Jean-Pierre},
  title   = {Quelques applications du th\'eor\`eme de densit\'e de {C}hebotarev},
  journal = {Publ. Math. Inst. Hautes \'Etudes Sci.}, volume = {54}, year = {1981},
  pages   = {123--201}, doi = {10.1007/BF02698692}}

@article{SutherlandZywina2017,
  author  = {Sutherland, Andrew V. and Zywina, David},
  title   = {Modular curves of prime-power level with infinitely many rational points},
  journal = {Algebra Number Theory}, volume = {11}, number = {5}, year = {2017},
  pages   = {1199--1229}, doi = {10.2140/ant.2017.11.1199}, eprint = {1605.03988}}
```

Not given BibTeX (not consulted at any depth): Shimura's book, Chen 1998, Baran 2010 (data appear only as quoted
by Rebolledo–Wuthrich), Hartshorne, Farkas–Kra, Faltings 1991 (data only via EHK's reference list).

---

## Addendum: revision 1 (answer to cold read 1), 2026-12-07

Sources consulted for the revision. Read at full text: 0. Partial reads at the cited places: 9
(Poonen, Sutherland–Zywina, Shnidman–Sweeting ×2, SGA 4 XVIII §3.2, Serre 1972 p. 299, Altman–Kleiman,
Cadoret §2.5–2.6, Charles). Abstract/metadata only: 1 (Brosnan–Pearlstein). Secondary only: 4 (Faltings
1991, Griffiths 1969, Clemens 1983, Nori 1989).

22. **Poonen, "Gonality of modular curves in characteristic p"**, Math. Res. Lett. 14 (2007), no. 4,
    691–701 (arXiv journal-ref). arXiv:math/0601141v2. Cache key `arXiv:math/0601141` (added),
    sha256 c27bdf5fe28a1f9ee0947d162d0fb798de281fbcf61ecef54b1b495b2038086c.
    - Prop. 2.1 (Castelnuovo–Severi, g ≤ d₁g₁ + d₂g₂ + (d₁−1)(d₂−1) for F = F₁F₂, k perfect), proof
      "See [Stichtenoth1993, III.10.3]". Lemma 2.2 and Cor. 2.3: a subfield of k(X) generated by elements
      of degree d is d-controlled ([k(X):F] = d/e, genus ≤ (e−1)²). Prop. 2.4 (tower theorem) applies this
      to Galois conjugates. Read depth: **partial**, §1.1–§2 (pp. 1–5). Version: arXiv v2.
    - Replaces the Stichtenoth citation (whose theorem number was secondary only).
23. **Sutherland–Zywina** (item 21 above): Proposition 2.7 (arXiv v5, §2.6): for E/Q with j ∉ {0,1728},
    ρ_E(Gal_Q) is conjugate in GL₂(Ẑ) to a subgroup of G iff j ∈ π_G(X_G(Q)), for G open with −I ∈ G and
    det G = Ẑ^×. Read depth: **partial**, abstract, §1, §2.6–2.7. Cache key `arXiv:1605.03988` (added),
    sha256 248bde4f347198204bd7c7a669122a8cf5b701d208e3ab0940f635ab1a6c76c7. Closes the open pinpoint.
24. **Shnidman–Sweeting**, arXiv:2612.00336v1 ("Nonvanishing of modified diagonal classes via semistable
    reduction"), cache key `arXiv:2612.00336`, and arXiv:2612.00332v1 ("Griffiths non-vanishing in
    families of triple products of curves"), cache key `arXiv:2612.00332` (both already cached).
    - Theorem 13.2 (verbatim): t ∈ Q^× with (a) a prime q > 2, v_q(t) > 0, (b) 2-adic image Γ(2),
      (c) a prime p ≡ ±5 (mod 12) with v_p(t−1) > 0; then dim_Q Gr¹(E³_Q̄) ⊗ Q = ∞, for E: y² =
      x(x−1)(x−1+t). Remark 13.6: "When ordered by height, 100% of t ∈ Q^× satisfy the three
      conditions of Theorem 13.2." Lemma 13.3 is Nori's eigenspace observation ([18, Prop. 1]).
    - Families paper, Corollary C: for 100% of u ∈ K∖{0,1,−3} ordered by height, E_u: (u+3)y² =
      x(x−1)(x−u) has rk Gr¹(E_u³) ≥ 1.
    - Read depth: **partial**: 2612.00336 intro (Theorem C), §13 through Remark 13.6; 2612.00332 intro
      through Corollary C. Version: arXiv v1. These pinpoints match the companion's verbatim quotations.
25. **SGA 4 XVIII** (item 12 above), further read: Théorème 3.2.5 statement and proof sketch and 3.2.6
    ((3.2.6.1), (3.2.6.2): H^{2d−i}(X, F^∨(d)) ≅ H^i_c(X, F)^∨ for X smooth over an algebraically closed
    field, Z/n coefficients). Searched the exposé for a comparison with classical Poincaré duality:
    only Lemme 1.6.6 (2e démonstration, finite étale covers of curves) — searched, nothing general found.
    Used for the Gysin comparison proved in Proposition `prop:comparison`(2), which replaces the
    Colliot-Thélène–Skorobogatov citation (that source only gives a sketch reference).
26. **Serre 1972** (item 8 above), §4.4 "Image de ρ", Théorème 3, p. 299: "Si E n'a pas de
    multiplication complexe, ρ(G) est un sous-groupe ouvert de ∏ GL(T_ℓ)." Read by Tesseract OCR (fra)
    of pdf pages 40–43 of the cached scan, sha256 93970ed9…f01d5; not verified against the page image
    beyond the OCR. Depth: **partial** (pp. 297–300).
27. **Altman–Kleiman, "Foundations of the theory of Fano schemes"**, Compositio Math. 34 (1977), no. 1,
    3–47. Cache key `numdam:CM_1977__34_1_3_0` (already cached). Statements read: (1.12) (X smooth ⇒ F
    smooth), (1.16)(i) (dim X = 3 ⇒ F geometrically connected), (3.3)(i) (relative Fano scheme as a
    closed subscheme of H × G representing flat families), (4.2) (smoothness of Z/H of relative
    dimension (r+1)(m−1) − binom(d+r, r) along lines in smooth fibres). Depth: **partial**.
    Bibliographic data: as in the companion's bibliography (volume, number, year, pages); journal and
    pages consistent with the Numdam key.
28. **Cadoret** (item 3 above), further read: Fact 2.5.2 ((2.5.2.2): mod-ℓ families, conclusion for
    ℓ ≫ 0) and Theorem 2.6 ((2.6.1.2) ℓ-adic, intersection over ℓ ∈ Σ; (2.6.2.2) mod-ℓ, ℓ ∈ L infinite,
    under (2.5.2.2) and (I)). Depth: **partial**, preprint.
29. **Charles, "On the zero locus of normal functions and the étale Abel–Jacobi map"**, Int. Math. Res.
    Not., Article ID rnp184 (Advance Access 15 December 2009), doi:10.1093/imrn/rnp184 (first page of
    cached published PDF, key `10.1093/imrn/rnp184`, sha256 4001c07c…a2ff; arXiv:0902.1948v3, sha256
    524784c4…588c). Read: abstract and introduction (Green–Griffiths conjecture on algebraicity of the
    zero locus, proved by Brosnan–Pearlstein and Saito as stated there). Depth: **partial**.
30. **Brosnan–Pearlstein, "Zero loci of admissible normal functions with torsion singularities"**, Duke
    Math. J. 150 (2009), no. 1, 77–100 (arXiv API journal_ref of arXiv:0803.3365). Depth:
    **abstract/metadata only** (arXiv API). Cited only for the notion of singularity of a normal function.
31. **Faltings, "Diophantine approximation on abelian varieties"**, Ann. of Math. (2) 133 (1991),
    549–576. Depth: **secondary only** (EHK reference [25], cached arXiv:1008.3675, partial). Data from
    that list; not verified against the journal.
32. **Griffiths 1969, Clemens 1983, Nori 1989.** Depth: **secondary only** (the companion paper's
    related-work section, which records pinpoints; bibliographic data copied from the companion's
    bibliography).
33. **Rouse–Sutherland–Zureick-Brown** (item 16 above): cited for the §4 statement (Mazur, Serre §8.4,
    Bilu–Parent; Zywina Prop. 1.13) as quoted there; the underlying papers were not consulted, and are
    not cited directly.

Not identified at a consultable source: Green–Griffiths, "Algebraic cycles and singularities of normal
functions" (no arXiv record found by the API query `au:Green_M AND au:Griffiths_P AND ti:normal`); the
paper refers to Brosnan–Pearlstein and Charles instead. Frey 1994 remains **review only**; it is now cited
only as the origin of EHK Theorem 9, which is the statement used (read at the statement).
Cache additions this session: `arXiv:math/0601141`, `arXiv:1605.03988`.

## Addendum (response to cold read 2, 2026-12-07)

34. **Cadoret 2021** (item 3; cache `10.1090/conm/767/15406`, sha256 6d772d8d…af9). Re-read at (2.1.3.2) (conditions (+), quasi-perfect, quasi-coinvariants), Fact 2.5.2 (2.5.2.2), Theorem 2.6 (2.6.2.2) and Remark 2.8.1, against rendered page images of pp. 3, 6, 7 of the preprint (the text extraction drops the overlines on Δ̄, Π̄). Readings used: (+) concerns an open subgroup of the geometric group Δ̄; quasi-coinvariants concern proper subobjects W_ℓ ⊊ V_ℓ in Mod(Δ̄); (T) is automatic for p = 0 (2.8.1); Fact 2.5.2.2 concludes for ℓ ≫ 0, while (2.6.2.2) is printed with "ℓ ∈ L". The paper says ℓ ≫ 0, implied by either reading. Depth: **partial**.
35. **Clemens 1983** (cache `10.1007/BF02953771`, sha256 ee74ae40…83af). Read: introduction, Theorem (0.2) (generic quintic: image of the Abel–Jacobi map tensor ℚ not finite-dimensional) and Corollary (0.3) (Griffiths group not finitely generated); attribution of Griffiths's theorem in the same introduction. Depth: **partial**. Supersedes item 32 for Clemens.
36. **Voisin, "The Griffiths group of a general Calabi–Yau threefold is not finitely generated"**, Duke Math. J. (cache `10.1215/s0012-7094-00-10216-5`, sha256 f67c2371…2eed). Read: introduction, Theorems 1 and 2 as attributed to Griffiths and Clemens, and the sentence extending Clemens's theorem to abelian threefolds by Nori [14] ("Cycles on the generic abelian threefold"). Depth: **partial**. Used as the secondary source for Griffiths 1969 and Nori 1989 (both now **secondary only**, through Clemens and Voisin); Voisin is not cited in the paper.
37. **Lilienfeldt, "Heegner cycles in Griffiths groups of Kuga–Sato varieties"**, arXiv:2107.06731v3 (cache, sha256 4ca132e9…306); published Math. Res. Lett. 31 (2024), no. 2, 459–509 (bibliographic data copied from the companion's bibliography). Read: abstract and contents. Depth: **partial** (abstract). Statement used: Heegner cycles for a fixed imaginary quadratic field generate an infinite-rank subgroup of the Griffiths group of a Kuga–Sato variety over a modular curve, generalizing Schoen for the Kuga–Sato threefold.
38. **Schoen 1986**, Duke Math. J. 53 (1986), 771–794 (bibliographic data from the companion's bibliography). Depth: **secondary only** (Lilienfeldt's abstract, item 37).
39. **Ellenberg–Hall–Kowalski Theorem 8** (item 6; same cache entry). Read at the statement (esperantist family, γ(U_i) ≥ c′|N_i|/(log 2|N_i|)^{2A}) and the effectivity remark of the final section. Depth: **partial**.
40. **Cadoret–Tamagawa II §1** (item 2; same cache entry): gonality of the covers X_n tends to infinity; Theorem 1.2 (Frey). Depth: **partial** (unchanged).

Sources read at full text in this addendum: none; all partial or secondary as marked. Cache additions: none.
