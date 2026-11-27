# Claim, proof, and novelty ledger

This ledger is the single home of every novelty, priority, or "to our
knowledge" statement about this paper. The manuscript, its README, and any
summary quote a row here or point to it; none states such a claim on its own.
As of November 2026 the manuscript and README contain no novelty or priority
sentence.

Literature posture rests on the November 2026 audit of the field-general
results. That audit read no external source at full text: the decisive
passages were read in part (named sections of arXiv versions), and the rest at
abstract, metadata, or secondary level. MathSciNet was not covered and zbMATH
Open was not queried, so any novelty sentence derived from a row below must
keep "to our knowledge".

| Claim family | Proof status | Literature posture | Manuscript action |
|---|---|---|---|
| Field-general rigidity and reconstruction (`thm:main`, `cor:reconstruction`) | written proof; no Lean formalization | No predecessor located in the audited coverage (OpenAlex and Crossref citing sets of the cited seeds, partial Semantic Scholar, targeted web search). The final algebraic step is partially anticipated over the reals by Artstein-Avidan–Slomka, Theorem 1.7 (arXiv numbering; published version not read). | Artstein-Avidan–Slomka credited in Related work. No novelty sentence. |
| Punctured division-table lemmas (`lem:isotopy`, `lem:frobenius`) | written proof | Partial anticipation. Without the puncture, `lem:isotopy` corresponds to Albert's theorem that isotopic groups are isomorphic (Albert not read; via Bailey–Cameron–Praeger–Schneider, Section 2). The functional-equation core over the reals is Artstein-Avidan–Slomka, Lemma 3.6. The two-field, characteristic-free form over every field with at least five elements, from four independent bijections of the punctured alphabet: not located. | Albert credited after `lem:isotopy`; Artstein-Avidan–Slomka in Related work. No novelty sentence. |
| Four pencils over any field (`cor:four-pencils`) | written proof assembled from `prop:normal` and `lem:frobenius` | Planar analogue of Artstein-Avidan–Slomka, Theorem 1.7 with n = 2, which is over the reals, for whole lines and injective self-maps. A field-general, punctured, two-field form was not located; the published version of that paper was not read and its citing set was screened by title only. | Stated as a corollary and compared in Related work. No novelty sentence. |
| Local trace test and quadratic recognition (`lem:local-trace`, `thm:recognition`) | written proof and reference recognizer | Partial anticipation of method: triangle (edge-degree) counting recognizes intersection graphs of linear uniform hypergraphs at large edge degree (Jacobson–Kézdy–Lehel, not read; via Naik's survey, Section 5). The query lower bound is the standard adversary argument and carries no priority claim. A frame-graph recognizer with a coordinate certificate in O(n^2): not located. | Jacobson–Kézdy–Lehel placed beside the local trace test; optimality proof labelled as the usual adversary argument. No novelty sentence. |
| Adjacency-list recognition (`prob:list-recognition`) | open problem | Not solved in the audited coverage. The running time of the Jacobson–Kézdy–Lehel algorithm is unread, so the problem is not asserted to be open beyond that coverage. | Stated as a problem without a novelty claim. |

Open gaps that gate any future novelty sentence: MathSciNet and zbMATH Open
searches; the full text of Jacobson–Kézdy–Lehel; the published version of
Artstein-Avidan–Slomka; and two 2023 papers citing it on the fundamental
theorem of affine geometry, screened by title only.
