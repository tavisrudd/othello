# Claim–proof–novelty ledger

Each row names a manuscript statement by its stable label, where it is proved, what it rests on,
and its novelty status. Novelty text lives only here; every other surface quotes these rows or
points to them. Evidence for rows N1–N4, with the read depth of every source, is
`literature-audit.md` in this directory; every novelty sentence keeps "to our knowledge".

| Row | Label                                                                                                                         | Proved in     | Rests on                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| C1  | `thm:certificate`                                                                                                             | §4            | machinery of §3; Serre open image; return lemma `lem:return` with `lem:integral-model` (proved here, rational and conjugate markings); specialization Prop. 3.7 of the tower paper (v0.4.0), which rests on `lem:fano-projector`                                                                                                                                                                                                                                  |
| C2  | `thm:cert23`, `cor:loc23`                                                                                                     | App. C        | App. B (construction after the Selmer paper §2, proved here); `lem:fano-triangle`; `prop:cert-computation` (`certificate23`, `fixedlines23`, `crosscheck23` bundles; the value N_s also from the printed table, `valuetable`)                                                                                                                                                                                                                                     |
| C3  | `prop:certificate-23`                                                                                                         | §5            | C2; `prop:sibling-sign`; `census23`, `sibling` bundles                                                                                                                                                                                                                                                                                                                                                                                                            |
| C4  | `thm:family`                                                                                                                  | §5            | C1, C3; CM list for t in Q                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| C5  | `thm:explicit`                                                                                                                | §5            | C4, C12; Hensel data and census at 23 and 47 (`census23`, `arith47`); `lem:sieve`; CM list; `rem:square-class` (identities in `arith47`) for the contrast in (3)                                                                                                                                                                                                                                                                                                  |
| C6  | `prop:chebotarev`, `thm:per-prime`                                                                                            | §6            | C1, C3; `prop:sibling-sign`; Chebotarev; `lem:spread` (non-effective finite set)                                                                                                                                                                                                                                                                                                                                                                                  |
| C7  | `thm:density-one`                                                                                                             | §6            | C6; `lem:sieve`; CM list                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| C8  | `prop:sibling-sign`                                                                                                           | §3.3          | tower paper Lemma 3.4 (v0.4.0; rests on φ_t, checked by `velu.py`); Néron–Ogg–Shafarevich; identities and checks in the `sibling` bundle                                                                                                                                                                                                                                                                                                                          |
| C9  | `prop:653`                                                                                                                    | §7            | exact computation (`sibling` bundle), including both cycles; no certificate at 653 is claimed                                                                                                                                                                                                                                                                                                                                                                     |
| C10 | `lem:fano-h1`, `prop:fano-edge`, `lem:cert-degree`, `lem:fano-projector`                                                      | App. B        | tangent bundle theorem and Plücker nondegeneracy (Clemens–Griffiths 12.37, Lemma 10.2; equivariance proved here); Milne Thm. 3.2; Clemens–Griffiths (3.7), Lemma 3.4, §4, 11.19, 13.1; identities in `detector-23/identities.py`                                                                                                                                                                                                                                  |
| C11 | `thm:cert47`, `prop:cert-computation-47`                                                                                      | App. C        | C13 (the swap relation enters only through ε² = 1); App. B; `prop:cert-computation-47` (`certificate47` bundle: PARI/GP and Python implementations, Singular and SymPy smoothness; the value N also from the printed table, `valuetable`); from 23 only `prop:cert-computation`(1) and #R_9(F_23) = 21                                                                                                                                                            |
| C12 | `prop:certificate-47`                                                                                                         | §5            | C11; `prop:tower-at-p`; `arith47` bundle (cycle, condition (T), siblings)                                                                                                                                                                                                                                                                                                                                                                                         |
| C13 | `lem:cert-c-constant`, `lem:cert-swap`, `cor:cert-swap-sign`, `lem:cert-fixed-odd`, `lem:fano-triangle`, `lem:integral-model` | App. B, C; §3 | Clemens–Griffiths polarization (as in `lem:cert-degree`); Altman–Kleiman and BLR over the curve of admissible markings, smooth proper base change and a linear-algebra lemma (`lem:cert-c-constant`); `lem:fano-h1`; no CM at the generic member; R_t(Q(s))[2] = 0 from #R_9(F_23) = 21; the sign ε = −1 (`cor:cert-swap-sign`) rests on C2, is confirmed by the comparison of the two markings at 23 (`valuetable`), and is used only in a Lefschetz check at 47 |

Method attributions (no novelty claim): the appendix proving the certificate at 23 follows the
method of the detector theorem of the Selmer paper (Theorem 3.2), re-deriving its arithmetic
diagonal, fixed-line identity and linear algebra with the same objects (same method, not an
independent one). Appendix B reproduces the construction of the Selmer paper §2 (v0.6.0) with
proofs; the construction originates there. `prop:sibling-sign` plays the
role, for 3-isogenies and the root model, of Shnidman–Sweeting Lemmas 13.4–13.5 [arXiv:2612.00336];
no priority is claimed for it.

Novelty rows:

- **N1 (positive proportion; `thm:explicit`).** "To our knowledge, this is the first result giving
  an infinite-dimensional symmetric-fifth summand of the rational Griffiths group of `E^5` for a
  positive proportion of elliptic curves over `Q`. Evidence: `literature-audit.md` (MathSciNet not
  covered)."
- **N2 (density one; `thm:density-one`).** "To our knowledge, no earlier result gives an
  infinite-dimensional symmetric-fifth summand of the rational Griffiths group of `E^5` for a
  density-one set of elliptic curves over `Q`. The statement rests on the computer-assisted proof of
  the certificate at 23 in the paper's appendix. Evidence and gate as in N1."
- **N3 (comparison, mandatory wherever N1 or N2 is quoted).** "Shnidman and Sweeting
  [arXiv:2612.00336, Theorem 13.2 and Remark 13.6] prove that `Gr_1(E^3_Qbar) ⊗ Q` is
  infinite-dimensional for 100% of the curves `y^2 = x(x−1)(x−1+t)`, `t ∈ Q`, ordered by the height
  of `t`, using a 2-isogeny tower and Nori's eigenspace lemma, and remark that a similar argument
  works over suitable number fields. For those curves `Griff^3(E^5_Qbar)_Q` is therefore already
  infinite-dimensional, through `Z ↦ Z × E × {O}`, a subspace killed by the symmetric-fifth
  projector; those curves have full rational 2-torsion and form a set of density zero. Our results
  concern the symmetric-fifth summand on `E^5` in codimension three and are stated for elliptic
  curves over `Q` ordered by naive height."
- **N4 (a single curve).** No priority sentence. "The first curve for which this summand was shown
  to be infinite-dimensional is 176c2 [tower paper]."

Not to be written anywhere: "first density result for Griffiths groups of elliptic powers", "for
odd symmetric powers", "first non-CM examples", "most elliptic curves" attributed to
Shnidman–Sweeting, a uniform 3-adic level from Rouse–Sutherland–Zureick-Brown Lemma 3.1.2, a
citation of Brumer's Lemma 4.3, or a Griffiths-group result on `E^3` attributed to Schoen 2000 or
2002 (not verified against either paper).

Surfaces quoting these rows: none (the manuscript and README carry no novelty sentence; the
manuscript's related-work paragraph states the content of N3 without a priority claim).
