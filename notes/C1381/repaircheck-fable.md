<!-- C1381 repair check: the same Fable red-team agent, 2026-12-06; repairs at 6ed0073b6; verbatim -->
# Repair check for C1381: `notes/C1381/repairs.md`

Both blocking defects and all ten non-blocking items are resolved, and the repairs introduce no new mathematical defect. I read `repairs.md`, `rh.py` and `localclasses.g` in full and reran the short replay: `replay OK` in 2m12s, hashes match, repository unchanged.

## Blocking defects

| Defect | Status | What I checked |
|---|---|---|
| 1, reducibility of the section curve | resolved | Lemma 1.2: a rational point over an unbranched `j` is a smooth point on a unique geometric component, which is then defined over Q. |
| 1, equidistribution | resolved | Lemma 1.3: the crude bound `7^4` on the 7-part of the linear-and-permutation quotient is enough against `7^7`. This is simpler than my sketch and avoids the twist argument. |
| 1, wrong fraction at j = ∞ | resolved | Proposition 1.5 counts cycles through the `w = 0` coordinate and uses no per-element fixed-point bound. I rechecked the arithmetic: `22362/117649`, `g ≥ 11182`. |
| 2, local classes and complex conjugation | resolved | Lemmas 2.2–2.3 and Propositions 2.4–2.5: even order of `D`, then `H^1(⟨x⟩, M_sib) = 0` by freeness or odd order. The count 864 = 54 · 16 is right. |
| 2, `N_geom = M_sib` | resolved | Proposition 2.6 is independent of 2.4, so there is no circularity. It also shows the two `P_8`-roots over each `j_e` are siblings without appeal to the computation. |

## Non-blocking items

| Item | Status |
|---|---|
| 1, finite set Σ | resolved; `Σ_1 … Σ_8` cover every exclusion I listed |
| 2, imports | resolved; statuses quoted from C1377, closed-point specialization dropped |
| 3, derived fractions | resolved; Lemma 1.4 by hand, and `rh.py` enumerates all `7^6` points |
| 4, level-7 exceptional `S_4` | resolved; the hand proof is correct |
| 5, transitive rows | resolved |
| 6, scope of "exceptional" | resolved |
| 7, Cartan paragraph | resolved (scoped out of Theorem C) |
| 8, unverifiable references | resolved |
| 9, exhaustiveness of the avoider list | resolved, given GAP's primitives; the descent proof is correct. The unpruned `LONG` route was not rerun by me or by the repair worker. |
| 10, replay time | resolved |

The three claim-level corrections (claim 1 wording, Theorem A hypotheses, the §0.3 overstatement) are also made correctly.

## New defects introduced

None mathematical. Three cosmetic points, none affecting a conclusion:

- **§3.9 induction.** The inductive step should say "a Γ-conjugate of `H_{i+1}` is visited, either as the enqueued representative or as the earlier group it was deduplicated against". The text names only the first case; the argument is unaffected.
- **§4, transitive case.** The phrase "its determinant mod 9 is surjective" should read "the cyclotomic character mod 3 is surjective". The geometric subgroup has index 2 in Γ, and only that quadratic character is visible in `PGL_2(Z/9)`.
- **§4, Chebotarev step.** "Galois closure of `M_w/K`" is redundant, since `M_w` is already Galois over `K`.

## Restated Theorem C

The statement in `repairs.md` §4 matches section 5 of my report word for word in hypotheses and conclusion. The surrounding material improves on mine correctly:

- Σ is now an explicit union, so the finite exclusions are auditable.
- The proof assembly names which piece of Σ each step uses.
- Consequence (a) is restated with the "own-parameter, depth-0 route" scope and a complete case analysis at levels 3 and 7.

The theorem remains conditional on the C1377 imports as listed there, and through them on the certificate at 23 and the companion's edge-map construction.
