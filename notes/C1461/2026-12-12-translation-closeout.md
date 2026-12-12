# C1461 · Which changes of the integral can a loop produce?

12 December 2026. Private research in cubic-threefolds. All arguments are by hand. No computational certificate, literature priority finding, release or change to `sunset-order`. Take dimension two, unit powers, odd edge count and fixed positive masses whose subset sums are all distinct.

## Read this first

A loop can change the uncut Feynman integral by a closed period. Ask what changes remain possible if the loop must bring **every closed period** back to itself. Use $\Lambda$ for the full free middle homology, $L$ for the span of the translates of the physical vanishing sphere and $K$ for this smaller group of actual shifts. Identify a cycle with $2\pi i$ times its residue period. C1460 proves finite index. C1461 determines the following numbers.

| Edges | $[\Lambda:L]$ | $[L:K]$ | $[\Lambda:K]$ |
|---|---:|---:|---:|
| Three | 2 | 1 | 2 |
| Five | 192 | $2^{14}$ | 3,145,728 |

1. `2026-12-12-meridian-lifts.md` identifies the actual affine generators and proves the three-edge result. The paths run above the signed sums before squaring. Only closed homology is transported in the mass variables. The physical branch fixes the column at the final stem.
2. `2026-12-12-five-edge-kernel.md` proves the two inclusions at five edges. Here $L/K=(\mathbb Z/2)^{10}\oplus(\mathbb Z/4)^2$. Once the closed element is known to belong to the closed group, its column modulo $K$ is determined at level eight on $L$, sharply. This is distinct from level 48 for closed membership on $\Lambda$.
3. `2026-12-12-quartic-cover.md` describes the consequence for a reader who wants the geometry first. Without the requirement that the closed periods return, the shifts visit exactly four cosets modulo $K$. The permutation problem has the rational quartic model $s/a=z^2(2-z^2)$ with $a=(\sum m_i)^2$. Its normal closure has degree eight.
4. `2026-12-12-odd-kernel.md` proves $2^{(n+1)/2}L\subseteq K$ and gives a finite test for the entire affine image for every odd $n\ge5$. The upper bound on the exponent is not claimed sharp. No test was run at seven.

Use the jump and marking, C1458 integral monodromy and C1459 closed congruence results. The revised finite affine action lemma uses the congruence subgroup theorem on the **closed group** via the actions on $L/(K+mL)$. Neither a prior finite-index result for the translations nor a congruence theorem for the affine group is required. See `../main/2026-12-12-sunset-d-review.md` for the review and the layer-zero exception.

## Verification

Sol independently recovered the upper-root stems, checked the relative sign, the parity upper bound, the odd-prime and congruence arguments, then checked the quartic and its normal closure. Terra checked the interior generators at two, including the last layer-two tensor. One proposed count correction was rejected. The even four-space consists of even strings in **five** bits, so ten weight-two labels is correct. A separate Astra check covered the stems, signs, three-edge argument, augmented free parameters and simultaneous finite test. The right inverse in the finite-test proof incorporates that check's simplification. These targeted reads take the C1458–60 inputs as given.

A fresh Astra journal-style read of the three proofs at 83a23b0aa recommended **accept after minor revision**, conditional on C1458–60. It identified the passage from local approximation to actual shifts and the uniform construction as the main advances. No blocking mathematical defect was reported. The revision names the continuity lemma, uses fourth powers to simplify the integral lower bound, localizes the sharpness witness and specifies column conventions. The separate quartic note received a targeted read. Priority and a fresh audit of the chain of imported proofs remain open before release.

## Mystery ledger · ej + tt

- **Settled.** The gap at three edges is exactly the orbit lattice index. Two nonphysical lifts recover a zero-column physical transvection. Subtraction gives the physical sphere itself.
- **Settled.** The extra two-adic loss at five comes from even word parities and two surviving coordinates after division by two. Deleting both endpoint generators keeps the mixed edge span and the full second layer. This provides actual pure shifts, even without short explicit words for the zero-column corrections.
- **Settled.** At five, allowing the closed periods to move exposes a dihedral quotient. The quartic detects all four classes using only the physical threshold. Neither the other singular points nor the infinite lattice of periods disappears from the full analytic continuation.
- **Settled uniformly.** Odd primes add no obstruction inside $L$. An augmented vertex matrix with one extra row gives pure shifts at a bounded depth at two. An integral right inverse kills the column while correcting the deep linear part.
- **Open.** The exact Smith factors in the five-edge statement refer to $L/K$. To determine $\Lambda/K$ as an abelian group one must locate the actual overlattice relative to the two exceptional coordinates. The scalar index needs no such choice.
- **Highest-value next question.** At seven edges, determine whether a nonphysical meridian acts nontrivially on the orbit of the zero column modulo $K$. A positive answer forces additional branch points in the finite cover. A negative answer would reduce the geometry to three branch values again. Start from the free parameter description and distances, before attempting finite enumeration. The seven-edge bound gives exponent at most sixteen inside $L$. This question concerns sunset integrals and is unrelated to the seven-observation level of `skewness-distribution`.
- No incidental cross-lane observation surfaced. The quotient and its cover are direct consequences of the task's translation calculation.
