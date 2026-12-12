# C1460 · The uncut sunset integral

12 December 2026. Private research. **Zero full external reads, five partial** in this bounded pass. See `2026-12-12-source-comparison.md` for the search, attribution and v2 sign calculation. No novelty clearance or release recommendation. No new computational evidence. The arguments are by hand. The published `sunset-order` stays unchanged.

## Verdict

The positive Feynman integral needs one extra solution beyond the closed periods. Even after supplying all those periods as coefficients, no nonlinear polynomial relation can eliminate one more derivative. The strongest further results concern several different mass lists simultaneously and actual loops fixing all closed periods. The distinction between algebraic and discrete monodromy matters here.

Use `../C1455/2026-12-12-uncut-affine.md` at 5f3764415, with the clarifications below. In dimension two take unit powers, $n\ge2$ positive masses, $p=n-1$, momentum squared $s$ and the positive normalization there. Let $d$ denote the closed order from `papers/sunset-order/sunset-order.tex`, Theorem `th:main`. It depends on mass multiplicities. The following statements use the private geometric inputs in `../C1458/sunset/sunset-monodromy.tex`. They do not all follow from the DOI alone.

| Question | Result | Evidence |
|---|---|---|
| Least homogeneous order over $\mathbb C(s)$ | $d+1$ | C1455 §§1–3 |
| Least order with rational forcing or polynomial nonlinearities, even over the closed solution field | $d$ | C1455 §§2–4 |
| What happens after polynomial clearing? | Polynomial source with a degree bound and explicit top coefficient | `2026-12-12-polynomial-source.md` |
| What if other graphs and ordinary logarithms are supplied too? | Joint independence of the first $d_i$ jets for pairwise inequivalent closed systems, $n_i\ge3$. Distinct generic mass multisets suffice | `2026-12-12-joint-order.md` |
| Can a loop fix every closed period yet move the integral? | Such translations have full lattice rank for distinct subset sums. More generally see the dimension and group hypotheses | `2026-12-12-discrete-translations.md` |

For example, four distinct masses have closed order six. For the positive integral, six derivatives are necessary even in a nonlinear equation, and seven are necessary in a homogeneous linear equation over rational functions. Four equal masses give three and four respectively. The discrete proof deliberately omits the rank-three orthogonal case. Do not restrict the order statements by this omission.

## Referee record and clarifications

A fresh Astra referee read the complete C1455 argument including §5 with the two stated inputs, without the drafting history. Recommendation **minor revision**. The referee judged the nonlinear lower bound the main contribution, found no blocking flaw in the proof or the constants, and requested the two details below. The referee accepted the progression from the positive integral through the source and affine group to independence. Priority was outside that read.

1. Use the **geometric** identification of the rank-$d$ closed system in C1458 §§1–2 and `th:all`, including regular singularity and irreducible monodromy. A claim about simple operators without regularity would leave an inference missing. For two edges use the explicit rank-one square root. Distinguish the irreducible action from nonsplitting. Both enter the proof of full translations in the complex Zariski closure. No arithmeticity is needed there.
2. In the permutation chart of C1458, write $B=A B_0$, $z_1=t_1/B$ and $z_j=t_j$ otherwise. The determinant from $d\log t_i$ to $d\log z_i$ is $1-t_1\partial_1\log B$, a unit at the crossing. Write $J$ for its inverse. With $t=1/s$, $Z'=\prod_{j>1}z_j$, the first factor in the $s\omega_s$ integral, up to orientation, is
\[
 J\,\frac{dz_1/z_1}{t/(z_1 Z')-1}
           =J\,\frac{Z'\,dz_1}{t-z_1 Z'} .
\]
There is no pole at zero for fixed nonzero $t,Z'$. The residue at $z_1=t/Z'$ gives the period of $s\eta_s$ after the first integration, with fixed orientation and contour constants. Divide by $s$ on both sides to compare with $G_0$, the angular probability integral. The leading term fixes the proportionality, independently of the orientation chosen to identify the line.

The main checks are independent of a proposed expansion. The volume of the log-coordinate range ball is $n u^p$, so $I(-R)\sim n\log^p R/R$. Neither a closed solution nor its sum with a rational function can supply that log degree. Inverting the measure gives $J(z)=I(1/z)/z$ with density $h(1/t)/t$. Distributional differentiation has the positive Cauchy-transform sign and polynomial clearing leaves only endpoint distributions plus polynomial correction terms. This proves rationality before the local refinement. By the regular singular extension the top forward difference at $t=0$ is
\[
          (U-1)^p I=(-1)^n n!(2\pi i)^p G_0 .
\]
Its nonvanishing also rules out a fixed lift directly. The elementary two-edge expression gives $4\pi iG_0$ and source $-2$ for the polynomial normalization in the source note.

Separate targeted checks after the original referee read covered the stabilizer and dimension exceptions (Terra), integral jump and lattice inputs (Sol), the joint singular-support and coefficient-field argument (Astra), and threshold rotation and top coefficient (Terra). All passed on their stated inputs. The joint note now distinguishes the original line from a later ramified cover. These were targeted checks. The combined set of extensions has yet to receive a fresh journal-style read. C1458 and C1459 remain dependencies, without a new independent verification here of their entire proofs.

## Mystery ledger · ej + tt + Feynman

- **Settled.** Why could the threshold pole disappear after clearing? The same analytic Morse coordinates work on both the real and imaginary slices. The two singular germs match up to the explicit rotation constant. The Euler polynomial then gives the highest possible source coefficient. For $q=1$ this gives the entire source.
- **Settled with hypotheses.** Does changing the mass list give genuinely different functions even at a common threshold? For distinct subset sums the full set of finite nonzero monodromy points recovers the list. This separates the translation summands. Two colliding lists with the same threshold need another invariant if their singular supports agree.
- **Settled with hypotheses.** The extra logarithm detects a cocycle component paired nontrivially with the crossing class. Commuting transvections or the trace on a parabolic subgroup obstruct descent of this cocycle to the closed arithmetic group. Hence actual loops supply a full-rank lattice. The precise index, thin images and the rank-three exception remain open here.
- **Attribution.** Hardouin's abstract radical theorem already explains the algebraic extension step. The printed signs of Vanhove v2 (18) and (52) disagree when compared in one variable. Keep this as a normalization check pending a later-version or author check. There is no need to rely on either sign.
- **Highest-value next test.** At three edges and distinct subset sums, use the integral presentation of C1459 §7 to compute the kernel lattice exactly. Compute the cocycle on a generating set of based loops with only the physical lollipop nonzero, then evaluate relators in the closed image and take their integral orbit span. The closed group alone does not determine the lifted generators. A separate problem is to eliminate the remaining vacuum integrals in the finite polynomial prescription.
- No incidental lead outside the requested comparison and its direct extensions. No change to Ergodis disclosure, paper sources, mirrors or releases.
