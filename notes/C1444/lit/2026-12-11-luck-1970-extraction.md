# Lück 1970, *Projektive Hjelmslevräume*: extraction for C1444

**Source:** H.-H. Lück, *Projektive Hjelmslevräume*, J. Reine Angew. Math. 243 (1970), 121–158. The paper was received on 18 June 1968, and footnote 1 reads "D 77", a dissertation number.

**Access:** Journal pp. 121–130 came from Tavis's screenshots in `~/screenshots/2026-12-11-23-39-11` through `-23-41-15`. Pp. 131–158 came from the scanned volume `~/Downloads/PPN243919689_0243.pdf`, which is image-only, with SHA-256 `4bffca3a07f79a07a16068f4f70f7f015eeef8595990e0dac592fc392d8ebf67`. Journal page n is PDF page n+5, and PDF page 125 is a different article inserted out of order.

**Read depth:** full text, by a Claude sub-agent reading every page at 120 dpi. The proof pages 139–145 and 149–152 were read for their statements only. The quotations below are verbatim German as transcribed by the sub-agent. The main session re-checked the load-bearing statements against the page images on 2026-12-11. These are Axioms I–VI (pp. 123–125), (3.14) (p. 134), the definition of "desarguessch" (p. 136) and Satz 4 with its uniqueness argument (p. 153). All match. Conditions 2 and 3 of "desarguessch" apply only when the space has a basis of exactly three points.

## Axioms (§1, pp. 123–125)

Lück starts from a point set 𝔐 with an equivalence relation, whose classes are the "benachbart" (neighbour) classes, and distinguished subsets called lines.

- **Axiom I.** Two non-neighbour points lie on exactly one line, written P∨Q. Nothing is required of neighbouring points.
- **Axiom II.** Every line has at least three pairwise non-neighbour points.
- **Axiom III.** If P∘P′ and Q∘Q′ with P ø Q, then the lines P∨Q and P′∨Q′ are neighbours.
- **Axiom IV.** This is a Veblen–Young axiom with side conditions excluding neighbours. In German: "Sind P₁,P₂,Q₁,Q₂,R ∈ 𝔐, P₂ ø P₁ ø Q₁ ø Q₂, R ø P₁∨P₂, Q₁ ∈ P₁∨R und Q₂ ∈ P₂∨R, dann schneiden sich die Geraden P₁∨P₂ und Q₁∨Q₂ in (mindestens) einem Punkt."
- **Axiom V.** A line that is not a neighbour of a finitely spanned Teilraum meets it in at most one point.
- **Axiom VI.** A basis exists.

The model is S(L,M), the direct summands of a free right module M over a local ring L. L is any ring with 1 whose non-units form an ideal; it need not be commutative or finite. Neighbourhood is defined by U ∘ V ⇔ U ≤ V + rad M.

## Main results

- **Satz 4 (p. 153).** "Ist 𝔖 ein desarguesscher, projektiver Hjelmslevraum, so gibt es einen und bis auf Isomorphie nur einen lokalen Ring L derart, daß 𝔖 isomorph ist zu einem projektiven Hjelmslevraum S(L,M)."
- **Rank ≥ 4 needs no extra hypothesis.** The introduction (p. 122) says: "Wir können dies uneingeschränkt zeigen, wenn der Rang mindestens vier ist." Desargues' theorem is proved in (3.14), p. 134, for any basis of at least four points.
- **Rank 3.** Here the definition of "desarguessch" (p. 136) asks for the Desargues closure theorem. If no line has four pairwise non-neighbour points, which is the residue field F₂, it also asks for the existence of collineations (Satz 2, p. 138).
- **Satz 3 (p. 148).** For rank at least 3, L is the kernel of the translation group.
- **Satz 5 (p. 155).** For rank at least 3, isomorphisms are induced by semilinear maps.
- **Satz 6 (p. 157).** Dualities correspond to regular semibilinear forms.

The paper does not mention finite rings, level ("Stufe"), nilpotent radicals, chain rings, or examples such as Z/p², dual numbers or Witt vectors. It gives no linear or cohomological form of any result.

## Bearing on C1444 (our inference)

1. **Priority.** Our collapse theorem is the first-order, linear counterpart of Satz 4 at rank ≥ 4, combined with Cronheim's classification of length-2 rings, which is not yet read. Lück states neither the linearization nor the classification. The match in threshold (rank 4, i.e. our r = 4) is exact.
2. **The geometric route to Lemma P for all q.** The plan is to build a Lück space from each word d ∈ ker(ext_r) with r ≥ 4 and verify Axioms I–VI. Axioms I, IV and V carry the work.
   - **Gap A, the length of L.** This looks closable by counting. A neighbour class in our model has q^{r-1} points, and in S(L,L^r) it has |rad L|^{r-1}, so |rad L| = q and |L| = q².
   - **Gap B, non-commutativity.** L could be F_q[ε], W₂(F_q), or the twisted dual numbers F_q[ε;σ]. The twisted ring must be excluded through F_q-homogeneity of the word. This is plausible but not yet written.
