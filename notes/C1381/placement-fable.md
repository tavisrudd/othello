<!-- C1381 placement and standalone assessment: the same Fable red-team agent, follow-up question from the supervisor for Tavis, 2026-12-06; verbatim -->
# Where Theorem C should live, and whether it can stand alone

This is answered from material already read, plus the density paper's title, abstract and introduction; nothing was modified. Page counts are estimates from the source lengths of the density paper's sections.

## 1. Placement: a new paper

Put Theorem C and Consequence (a) in a new paper that cites sym5-griffiths-density for the machinery. Do not fold it into the density paper.

- **What the density paper promises.** Its title says "for almost all elliptic curves over Q", and its abstract says one certificate plus Chebotarev plus a sieve gives density one, with "no further geometric computation". Theorem C is a different kind of statement: all but finitely many `j` outside four modular families, an ineffective result.
- **Coherence.** The density paper works one prime at a time (certificate, tower, sieve). Theorem C works with the Galois image of each curve (affine monodromy of a normal function, Goursat, avoiding subgroups, Riemann–Hurwitz, Faltings, level-3 and level-7 modular curves). The only overlap is the certificate definition and thm:certificate.
- **Length and referee burden.** The density paper is already long, with two computer-assisted appendices. Theorem C would add roughly 25–35 pages, a GAP/PARI bundle and a relative cycle-class construction.
- **Risk.** Theorem C rests on the C1377 torsor, which exists only as notes and is labelled "proved in the text, not machine-checked", with one step not checked at all. It also needs the two repairs from my report written out. Attaching that to a paper whose results are complete puts its acceptance at risk.
- **What can go into the density paper now.** The two cheap upgrades to prop:chebotarev (drop `Q(E_0[2])` and `Q(√−11)` from `M`) and a short remark that the cycle condition is automatic and a sequel treats the exceptional set.

## 2. Standalone feasibility, by source

| Component | Needed for | (i) reprove, pages | (ii) cite non-author | (iii) avoid |
|---|---|---|---|---|
| Certificate definition, condition (T), lem:moduli, lem:local-tower, prop:tower-at-p | Theorems A and C | yes, about 4 | no | no |
| thm:certificate (global towers, lem:regular, lem:separation, amplification, torsion bound, lem:aj, base change) | the conclusion "infinite-dimensional" | yes, about 10–12 | only pieces (Serre open image, Néron–Ogg–Shafarevich) | no |
| Return lemma (lem:integral-model, lem:return, prop:specialization) | condition (4) at every place | yes, about 5; prop:specialization is cited from the tower paper and I have not seen its proof | no | no |
| prop:sibling-sign | condition (5), the `S_4` | yes, about 2–3; elementary | no | no |
| Fano-cycle construction (Appendix on Fano cycles, projector, edge maps) | defines `X_t`; everything | yes, about 7–8 as in the density paper | no; the Selmer paper is the only source | no |
| Certificate at 23 (Appendix on local classes, line enumeration over `F_23`) | only `c ≠ 0`: one nonzero specialization | yes, about 15 plus the computation | no | not avoidable, but shrinkable |
| C1377 torsor: family class in `H^1(U, V)`, specialization at admissible points, monodromy `V ⋊ SL_2(F_7)`, local classes, genus | Theorem B hypothesis, finiteness of `b_w = 0`, the bound on the curve of sections | must be written for the first time, about 8–10 | no | no |

Notes on the table:

- **Certificate at 23.** Theorem C needs only that the global class `c` is nonzero. Any single nonzero local class at any admissible point would do, and the per-`w` Frobenius conditions come from Chebotarev, not from 23. The dependency is one bit, but that bit is a computer-assisted computation whose only source is the author's own work.
- **Certificate at 47, sieve, propagation, families.** None of these is needed.
- **C1377 gaps to close when writing.** The generic-point definition of the edge maps (C1377 imports it from the companion), an explicit bad-prime set if wanted, and the relative correspondence argument for the class. The local classes and genus are finite computations already bundled.
- **New in the paper regardless.** Theorems A, B and C, the two repairs, and the GAP/PARI bundle: about 12–15 pages.

## Overall verdict

- **Fully standalone, with no imports from the author's preprints or notes:** feasible in principle, since nothing depends on an unavailable result. It would run to about 70–85 pages, and roughly 45–50 of them would repeat the density paper nearly verbatim (machinery, Fano appendix, certificate at 23). I do not recommend it.
- **Recommended form:** a 30–40 page paper that proves the torsor results in full, since they have no other home, and cites the density paper for def:certificate, thm:certificate, lem:return, prop:sibling-sign and the certificate at 23. Its imports would then be one author preprint plus standard literature (Faltings, Chebotarev, Serre).
- **Hardest component to make self-contained:** the nonvanishing input, meaning the Fano-cycle construction together with the certificate at 23. It cannot be cited from non-author literature, cannot be avoided, and brings a computer-assisted enumeration with it.
- **Largest piece of new writing:** the C1377 torsor, because no referee-ready proof of it exists anywhere yet.
