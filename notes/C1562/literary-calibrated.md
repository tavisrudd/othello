# Calibrated literary addendum

**`sym5-fano-selmer` · revision `e7c922d86623d41f2c0209a6dd8889990112a0b8`**

**Recommendation — targeted minor revision.** The charter changes the ordering of the cold report’s priorities substantially.

## 1. Coverage and inferred identity

I checked the cold report against `brief.org`, all three calibration notes, the relevant style-guide provisions, the manuscript bibliography, both READMEs, claims B17–B21 and selected computational outputs. I inspected the title, abstract, introduction, section sequence, representative proofs in §§2–5, the continuous reciprocity argument in §6.8 and its surrounding comparisons, the computational discussion and conclusion. I checked selected rendered pages through `pdftotext`, particularly pp. 1–3, 36, 41–45, 52–56, 63–75 and 80–81. No computational replay or independent mathematical audit.

The cold reader identified the audience correctly. The inferred governing question, however, was integral generation in rank two (`cold.md:15–19`). That reading is understandable given the README opening and Theorem 1.1. The charter instead asks **how an explicit rational cycle forces central vanishing when the sign permits nonvanishing** (`brief.org:25–40`). The distinction matters especially for the proposed opening.

## 2. Audience and calibration

Retain the title and division of results. Both speak directly to arithmetic geometers studying Bloch–Kato. The existing assumptions about étale cohomology, automorphy and duality are appropriate.

The three calibration comparisons support the manuscript’s present architecture.

- **Peng.** §6.5 explicitly retains Hypothesis 3.2.3 in both ranks and explains why almost-all-primes vanishing is insufficient (`06b-packet-comparison.tex:26–52`, `two-routes.org:10–20`). Protect this explanation.
- **Liu–Tian–Xiao–Zhang–Zhu.** The separation of odd cohomology from product incidence, including the signed exceptional contributions, earns its space (`06c-incidence.tex:93–113,178–217`, `filtered-check.org:108–132,165–193`).
- **Liu.** The revised proof constructs a functional on \(Y\subset D(M)\) and obtains a one-sided bound. The calibration’s earlier discussion of \(W^\Phi\) supplies context, not a requirement to restore a full comparison (`review-passages.org:79–95`, `claims.md:654–674`).

These are targeted internal calibration notes. They support judgments about the mathematical interfaces, with limited evidence about broader journal stylistic conventions.

## 3. Calibrated scores

| Dimension | /10 | Evidence |
|---|---:|---|
| Structure | 8 | Explicit alternatives and return to the rational factor |
| Argumentative spine | 8 | One detected boundary connects the constructions |
| Clarity | 7 | The filtered passage still requires reconstruction |
| Elegance | 8 | Arithmetic diagonal and scalar extraction |
| Precision | 7 | Several local ambiguities below |
| Surprise and delight | 9 | Fixed lines, the unit plane and the surviving coordinate |
| Rhythm | 7 | Technical density largely justified |
| Economy | 7 | Some duplicated setup and computational inventories |

Rendered typography is **N/A** for this pass. Text extraction confirms the pagination concerns without supporting an independent visual assessment.

## 4. Passages to protect

Keep Lemma 3.5 and its explanation of the arithmetic ambiguity (`03-independence.tex:425–463`). Its structure provides a particularly good model for the later filtered argument.

Protect the exceptional-source table on p. 65, the actual image \(B_*=u_1B\) (`06c-odd.tex:201–221`), and especially the last sentence of §6.8.5, p. 70. The distinction between detecting an exponent locally and realizing a global coordinate is the intellectual reward of the direct argument.

## 5. Prioritized findings

**1. High — correctness-essential exposition.** In Lemma 6.13, pp. 67–68 (`06c-boundary.tex:135–170,183–237`), the diagrams and denominator arguments are present. The reader must nevertheless assemble the final identification. At the closing paragraph, explicitly connect a representative \(t\) above the image of the supported lift under \(b_1j\), its tame image representing \(u_*y\), and the vertex component of \(d_1t\). Preserve the common sign and both quotient ambiguities. This is the most valuable expansion under `brief.org:46–52,75–77`. Avoid suggesting that Frobenius invariants commute with reduction.

**2. High — precision for the managing editor.** The account following Proposition 6.9 and “A common place” suggests that both Hecke operators are constructed before choosing the place (`06c-integral-reciprocity.tex:31–33,43–45`). Lemma 6.11 explicitly permits the even representative to vary with level (`06c-deformation.tex:116–139,179–182,249–258`). Distinguish the fixed annihilator, denominator and reserved generating supports from its eventual representative. This matters more than the cold report’s proposed additional roadmap.

**3. Moderate — audience-essential convention.** At p. 41, “Frobenius has weight one” (`06a-fano-class-29.tex:29–33`) invites confusion with the charter’s weight \(-1\) convention. Use the arithmetic Frobenius absolute value \(q^{1/2}\), as already done in `06c-integral-reciprocity.tex:45–47`. Preserve the explicit normalization \(L(1/2,\Pi_0)=L(\operatorname{Sym}^5E/F,3)\) in §6.5.

**4. Moderate — adjacent-reader help.** At §6.8.5, distinguish once the precision \(L\), requested precision \(m\), and possibly smaller quotient length \(j\) (`06c-coordinate.tex:107–141`). The surviving exponent, followed by the choice of a cyclic coordinate, is the useful translation for a reader arriving from cycles. A general notation key or wholesale renaming would offer less help.

**5. Low — evidence navigation.** The cold report correctly identifies Table 7’s omission. A caption reference to §7.1 suffices. The calculations are documented there (`07-computational-checks.tex:145–160`) and classified in `verification/README.md:82–83,175–206`. The archived derivative interval contains zero, while the three twist intervals exclude it. §6.9 already keeps these inferences separate. Preserve that distinction.

**Preferences and corrections to the cold advice.** The proposed §6 roadmap already appears at `06-analytic-order.tex:3–6`. The outputs of §§6.6–6.7 are already explicit (`06b-period.tex:476–487`, `06b-packets.tex:3–10,410–414`). Further summaries would be redundant. A contents list, changed headings and greater prominence for seven are preferences. The Kummer restriction and K3 character wording are genuine precision concerns (`04-selmer-upper-bound.tex:312–331,539–566`, `07-computational-checks.tex:351–360`), but peripheral to this revision. Leave the independent algebraic sections intact. The repeated operational inventories are more dispensable than any of the filtered proof.

## 6. Opening architecture

Keep 176c2 and the two Fano cycles at the front. Introduce the positive-sign central-value question alongside the existing arithmetic normalization, then state the computer-assisted integral basis theorem in its present position. Bring forward the distinction between that independent result at seven and detection of one cycle at 29. Let the existing analytic theorem and its short explanation supply the alternative conditional implications, the three twist exclusions and the derivative bound. This can be accomplished by redistributing existing introductory prose.

## 7. Disposition

Further editorial change is warranted at the filtered inference and the fixed-versus-varying data. The cold report’s broader restructuring is unnecessary. The direct argument deserves its length where the integral comparisons carry mathematical information. The independent assessment of those comparisons and their hypotheses remains outstanding.
