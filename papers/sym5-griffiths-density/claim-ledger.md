# Claim–proof–novelty ledger

Each row names a manuscript statement by its stable label, where it is proved, what it rests on,
and its novelty status. Novelty text lives only here (`notes/literature-audit-conventions.md`,
"Novelty text has one home"); every other surface quotes these rows or points to them.
Evidence for rows N1–N4: `notes/C1375/literature-audit.md` (one source at full text; MathSciNet
NOT COVERED, so every novelty sentence keeps "to our knowledge").

| Row | Label                                | Proved in        | Rests on                                                          |
|-----|--------------------------------------|------------------|-------------------------------------------------------------------|
| C1  | `thm:certificate`                    | §4               | machinery of §3; Serre open image; specialization of the tower paper |
| C2  | `prop:certificate-23`                | §5               | certificate at 23 (imported, computer-assisted); `census23`, `detector23` bundles |
| C3  | `thm:family`                         | §5               | C1, C2; CM list for t in Q                                         |
| C4  | `thm:explicit`                       | §5               | C3; Hensel data; `lem:sieve`                                       |
| C5  | `prop:chebotarev`, `thm:per-prime`   | §6               | C1, C2; Chebotarev; `lem:spread` (non-effective finite set)        |
| C6  | `thm:density-one`                    | §6               | C5; `lem:sieve`; CM list                                           |

Novelty rows (wording from the C1375 audit, adopted verbatim):

- **N1 (positive proportion; `thm:explicit`).** "To our knowledge, this is the first result giving
  an infinite-dimensional symmetric-fifth summand of the rational Griffiths group of `E^5` for a
  positive proportion of elliptic curves over `Q`. Evidence: `notes/C1375/literature-audit.md` (one
  source at full text; MathSciNet not covered)."
- **N2 (density one; `thm:density-one`).** "To our knowledge, no earlier result gives an
  infinite-dimensional symmetric-fifth summand of the rational Griffiths group of `E^5` for a
  density-one set of elliptic curves over `Q`. The statement is conditional on the computer-assisted
  certificate at 23. Evidence and gate as in N1."
- **N3 (comparison, mandatory wherever N1 or N2 is quoted).** "Shnidman and Sweeting
  [arXiv:2612.00336, Theorem 13.2 and Remark 13.6] prove that `Gr_1(E^3_Qbar) ⊗ Q` is
  infinite-dimensional for 100% of the curves `y^2 = x(x−1)(x−1+t)`, `t ∈ Q`, ordered by the height
  of `t`, using a 2-isogeny tower and Nori's eigenspace lemma, and remark that a similar argument
  works over suitable number fields. Our results concern a different summand (`Sym^5` on `E^5`,
  codimension three) and are stated for elliptic curves over `Q` ordered by naive height."
- **N4 (a single curve).** No priority sentence. "The first curve for which this summand was shown
  to be infinite-dimensional is 176c2 [tower paper]."

Not to be written anywhere: "first density result for Griffiths groups of elliptic powers", "for
odd symmetric powers", "first non-CM examples", "most elliptic curves" attributed to
Shnidman–Sweeting, a uniform 3-adic level from Rouse–Sutherland–Zureick-Brown Lemma 3.1.2, or a
citation of Brumer's Lemma 4.3.

Surfaces quoting these rows: none (the manuscript and README carry no novelty sentence).
