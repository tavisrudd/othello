# C1446 · Return on the directed five-sample period audit

12 December 2026 · Private response to the returned audit.

## Decision

**Accept the non-numeric argument with a required repair to Appendix C.** The ZIP's `02-candidate.md:191` asserts $d+y'-v(Q)\ge d$ from $e+v(Q)<2y'$. This implication is false, and the printed paragraph omits the direct $dQ$ bound in the missing subcase. The returned `E-period-check.md` §5.1 gives both a counterexample and the correct argument, but its opening decision and smallest-action note say the missing sentence is already in 02. The prior repository review identifies the omission correctly, and packet member 04 supplies a complete replacement. The proof requires one of those repairs. The counterexample refutes the intermediate implication and leaves the intended local estimate intact.

With the repair, the geometric and arithmetic argument gives $R=(T/T_*)^2\in\mathbf Q_{>0}$ and $8R\in\mathbf Z$, with $T_*=4kK(k)^2/15$. An independently accepted enclosure strictly inside $7/8<R<9/8$ then proves $T=T_*$. The divisor-five statistic gives $d_5=20T/\pi^2$. The elliptic expression for $d_5$ follows from these links. The eta-period identification uses the ratio of the two special values, and each special value gives the Gamma expression on its own side. The numeric gate is left to Tavis.

## Coordinator's corrected reading copy · C1446 in clebsch

Use the frozen 02 text with the following substitutions. They supersede the
unqualified acceptance in the returned report. The direct arithmetic replay
is now complete. These are private research notes for the proof owner.

**02:116, persistent fibres and loop.** Approach 1 along the real interval
from the basepoint, make one small positive circuit around 1 and retrace
the approach, avoiding 0. On the small disc at 1 remove fixed open discs
in the base $t$ around $0,1,\infty$. The torus and collapsing sphere at
the entry point are compact and avoid those fibres. Choose the discs
small enough to miss the cycles and take the parameter disc small enough
that their boundaries consist of regular fibres. Away from a Milnor ball
at the moving node the remaining proper family, including its boundary,
is a submersion over the disc. It is differentiably trivial there by the
proper submersion theorem with boundary. The local variation is the
ordinary quadratic Picard–Lefschetz reflection. Including these cycles
in the resolved fibres gives $\delta'=\delta+(\delta\cdot S)S$ on their
classes without needing simultaneous resolution of the removed fibres.
The intersection computation in 02:114 then gives $\delta\cdot\delta'=1$.

**02:191, after the definition of $Q$.** Measure the differential using
the two continuous coordinate derivations in the smooth source chart.
They kill the constant uniformizer and preserve the valuation filtration,
so extend to the completion. Put $a=v(Q)$. If $e+a<2y'$ the two terms in
$F_X$ have unequal valuations, giving $v(F_X)=e+a$. For $a\le y'$ the
differentiated equation yields $d+y'-a\ge d$. For $a>y'$ use
$ds\wedge dQ=ds\wedge dX$ instead. The direct estimate gives
$d+a-y'>d$. When $e+a\ge2y'$ we have $a\ge2y'-e$ and the two direct
estimates give at least $d+\max(-y',y'-e)\ge d-e/2$.

**02:224–237.** The C1446 replay bundle at `notes/C1446/2026-12-12-five-sample-e-replay/README.md`
contains the evidence, commands and independent separation check. The
returned script reproduced all 15 entries and both sums under two Python
versions. Thus $7/8<R<9/8$. With the corrected denominator argument,
$8R$ is the sole integer strictly between 7 and 9. Positivity gives
$T=T_*$, hence $d_5=16kK(k)^2/(3\pi^2)$ under the imports below.
This removes dependence on the optional $4R$ strengthening. The
original C1446 closed-form note, item 6, already records its Lawford
comparison. The remaining task is an independent read of the combined
proof, including these substitutions, before release.

## Required repair and finite-place check

1. In the Hensel version, write $a=v(Q)$ and $y'=v(Y')$. If $e+a<2y'$ and $a\le y'$, use the differentiated bound $d+y'-a$. If $e+a<2y'$ and $a>y'$, use $ds\wedge dQ=ds\wedge dX$ directly to get $d+a-y'>d$. In the other branch use $d+\max(-y',y'-e)\ge d-e/2$. For Hensel, measure the extended derivatives in the same two coordinate directions. The coordinate derivations kill a constant uniformizer, preserve its valuation filtration and extend continuously to the completion.
2. I favor substituting `04-differentials.md:3–13` for the post-scaling estimate in 02:188–191. The identity $F_X=Y^2/X+X(2X+A)$ handles positive $v(X)$ by a unit $B$ or, when needed, two terms of unequal valuation with $A$ a unit. For unit $X$ use $Q=X+A/2$ and the same two estimates. The pole case and $v(Y)=0$ follow directly from $v(dg)\ge v(g)$. This gives $d-e/2$ after normalization, with the constant scaling accounting for the additional $-h/2$. This version dispenses with the completion.
3. The source basis is justified at the smooth generic reduction of the indicated chart, which remains geometrically integral under constant extension. At the chosen place over 5, $v(\rho_-)\ge-5/4$ and $v(b_-)=-2$ give $v_5(R)\ge-1/2$, hence $v_5(R)\ge0$ by rationality. The finite chart in characteristic 3 needs $d=v(u)$ when $u$ reduces to zero. At 2 the infinity chart uses $d=\max(v(s),v(s-4))$. Its bound includes the target factor $\sqrt8/4$ and the source valuation $v(\Omega_-)=1$, yielding $v_2(R)\ge-3$. Together with the unit places this proves the denominator bound. The optional $4R$ argument can use the explicit lift $X/[w(1-w)]$ from the returned audit, but is dispensable.

## Geometry and normalizations

1. **Real slice and quotient (02:5–62, 03:3–11).** Regularity at zero follows from the two-value critical-point test, and the coordinate-difference tangent vector makes each tie wall null. The coarea factors and Newton determinant give $120/(6\pi^2)$, and the holomorphic residue gives $\int_M\eta=120T$. The chamber count and real self-intersection sign give $[M]^2=10$. The signed action preserves the residue. Its rank-three invariant space and the hyperplane disjoint from $M$ put $[M]$ in the period plane, giving $I_4=6T^2$. The degree-120 quotient and $\pi^*\omega_Y=2\eta$ give $\|\omega_Y\|^2=96T^2$. Push the integral class through a resolved graph by pullback and proper pushforward to get real period $240T$. This uses the pullback factor 2 with no degree division. On the quotient the 3-primary discriminant group distinguishes $\langle6,12\rangle$ from a determinant-only match. The primitive dual restriction and the graph period together select the norm-12 axis as real.
2. **Integral marking (02:83–126).** A radius slightly larger than one keeps the torus off the persistent fibres and the chosen square-root sheet single-valued. Over $t=-r$ the circle and the leftmost oval meet transversely at one lift over $X=-1/9$. Continue from a real basepoint toward 1, once around a small circle about 1, and back along the real interval, avoiding 0. The lift to the hypergeometric argument switches branches near $1/2$ without circling its logarithmic singularity at 1. Picard–Lefschetz and the single intersection give an integral unimodular $U$, so the continued period has the stated marking. Spell out the treatment of the persistent singularities on the unramified $z$-disc. One way to avoid a simultaneous-resolution import here is to excise small $t$-discs about $0,1,\infty$ on the small loop segment. The two cycles lie in the interior at the loop basepoint. Choose the boundary circles in smooth fibres uniformly over the $z$-disc. The compact family with boundary is smooth off the one moving ordinary double point, so the Milnor-ball argument gives the reflection there and inclusion into the resolved fibres gives it on the same classes. The real approach and return transport the cycles away from the excised centres.
3. **Two CM embeddings (02:128–160).** The cubic nome and the weight-four inversion fix the relative normalization of the two rows independently of $T$. Each integral transcendental lattice is $\langle6,12\rangle$ and admits a reflection to match the Hodge orientation. The complex isomorphism descends to a number field by taking an algebraic point of the finite-type graph locus. The unique norm-12 axes have nonzero real periods, so the algebraic pullback scalar is real and its square is choice-independent. Conjugation carries the isomorphism, the equation of its source, the form and $b_\pm$ together. Both comparisons give the same positive squared ratio, proving rationality without conjugating any transcendental period. The glue distinction between the two source markings is consistent with this argument and unnecessary for rationality.
4. **Enclosure and modular dependence (02:200–237, 03:13–23).** The chamber substitution gives the AGM integrand. The sign of $3(H')^2-2HH''$ gives the claimed midpoint and trapezoid directions. On the right, $q^2-s^2=4B\ge0$ and $q>0$ give $q\ge s$, as the prior review requests. The returned audit's numerical pass is a reported result. I checked neither the table nor its accumulation, the numerical tail cutoff, or the $T_*$ enclosure. Eta inversion on the positive imaginary axis gives $P_0=\sqrt8\,L(f,2)/(4\pi^2)$ by Mellin continuation. Using the $K$ value alone gives the Gamma expression for $d_5$ after the period gate. Using the $L$ value alone gives the Gamma expression for $16P_0$.

## Imports and remaining risk at the time of the non-numeric review

- Checked the published case 70a model, action and invariant lattice, and the characteristic-zero elliptic fibre table, section-to-lattice quotient and additive torsion injection. The input needed from 70a is the complex model and the rank of the fixed space for the symplectic kernel. The real slice and the quotient lattice have their own arguments. The oriented Shioda–Inose statement is confirmed in Shimada's Theorem 1.0.5. [Brandhorst–Hashimoto, §6.4](https://www.numdam.org/item/10.5802/ahl.88.pdf#page=15), [Schütt–Shioda, §4.5](https://arxiv.org/pdf/0907.0298#page=14), [Theorem 6.3](https://arxiv.org/pdf/0907.0298#page=23), [Lemma 7.8](https://arxiv.org/pdf/0907.0298#page=35), [Shimada, Theorem 1.0.5](https://home.hiroshima-u.ac.jp/ichiro-shimada/preprints/tssK3/singK3.pdf#page=4).
- Matched signature three in the cubic nome, the inversion normalization and $E_4$. Matched $L(f,2)=H^2/(192\pi)$ in the final row of Theorem 5 for the doubled exponents at 1 and 8, with $q=e^{2\pi i\tau}$. Matched $K(k)=\sqrt{(2+\sqrt2)/(128\pi)}\,H$ with elliptic nome $e^{-\pi\sqrt2}$ and the modulus convention. These are theorem imports. [Berndt–Bhargava–Garvan, (1.7), Theorem 2.10, Corollary 3.4 and Theorem 4.2](https://qseries.org/fgarvan/papers/alternativebases.pdf), [Rogers–Wan–Zucker, arXiv:1303.2259v2, Theorem 5](https://arxiv.org/pdf/1303.2259#page=10), [Wan–Zucker, (53)](https://carmamaths.org/resources/jon/LatticeSums/Ksums.pdf#page=14).
- The standard imports still used include residue and adjunction, the K3 lattice and Lefschetz theorem, crepant resolution and the degree formula, elliptic minimal-model and lattice formulas, Picard–Lefschetz, the hypergeometric and theta transformations, and the graph-locus and étale differential facts. The returned audit assumes unramified local resolution of the persistent ADE points. Pin that specific assertion or use the excision argument above. A simultaneous-resolution theorem allowing a ramified base change by itself does not justify the single circuit. The binary quartic, Keum and Doran–Malmendier inputs play no role in this chain.
- The concrete acceptance gap is to carry the 02:191 repair into the accepted proof, specify the marking loop and treatment of the persistent fibres, and accept the exact strict enclosure for $R$. The ZIP contains the six text inputs and manifest. The returned Markdown lists hashes for the replay and its stdout as separate artifacts. No numerical evidence or replay was verified here.

## Provenance

Read `~/Downloads/E-period-check.md` in full and compared it with all members of `~/Downloads/priority-2026-12-12-followup/E-period-check.zip` and the current `notes/main/2026-12-12-five-sample-e-review.md`. All six member hashes agree with the manifest, including candidate digest `02262dfa8f7b8986af8461b1b4800a34a874d3b540671221763186d85f790e91`. Source N matches at snapshot `68d479fdaf4f51579977957c95ba711ccaf6b439`. The current review adds an Appendix D note after that snapshot. The returned audit describes itself as a re-audit by the candidate's author. Sol independently checked the geometric marking and CM transfer. Terra independently checked the printed gap and the local repair. C1446's card lists `clebsch`, while this review was requested with the `cubic-threefolds` label and the report path under `notes/main/`.

## Mystery ledger before the coordinator’s replay

The norm-12 real axis and the two unequal real scale factors account for the apparent marking ambiguity. Rationality and the repaired finite-place estimate explain why a coarse enclosure can determine the scale. The exact remaining evidence is the accepted strict enclosure and the explicit geometric justification for transport on the stated loop. The optional $4R$ bound supplies no additional acceptance condition.
