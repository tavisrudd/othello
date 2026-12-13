# How far apart can the answers be?

[Private guide (PDF)](visual_proof/finite.pdf) · [Finite rule](../rule.org) · [Data cone](../cone.org) · [Policy model](../balance.org) · [Precision guide](../README.md) · [Build](#build)

Two noisy measurements of a Stieltjes transform at 1 and 16 come back as 24/25 and 6/25. Each may miss by 28% of its true value. What should you report at 4?

## Visual companion

[Read the six-plate proof](visual_proof/finite.pdf). Keep both readings fixed and move one atom away. The raw target can approach 3/10 from above and can reach 5/6. The optimal prediction on these readings is 15/34. For this fixed pair of settings the exact minimax relative error is 8/17.

Could an adaptive policy do better than every fixed list? Follow one legal branch of that policy. A fixed linear predictor using **its own branch list** matches or improves its worst-case error. The list depends on the policy. This private supplement assumes deterministic finite stopping, adversarial relative errors, a worst-case budget charged to the query list, unrestricted positive measures with finite nonzero transform at 1, and unrestricted predictions. It uses the finite data cone lemma from the private notes.

[![Cover. Two scaled truths at each site have error bars touching at 24/25.](visual_proof/pages/page-1.png)](visual_proof/finite.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-2.png" width="128" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-3.png" width="128" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-4.png" width="128" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-5.png" width="128" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-6.png" width="128" alt="Go to proof plate 5"></a>
<a href="#user-content-proof-plate-6"><img src="visual_proof/pages/page-7.png" width="128" alt="Go to proof plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Multiplying the reading at 16 by four gives 24/25 and puts both scaled truths between 3/4 and 4/3.](visual_proof/pages/page-2.png)](visual_proof/finite.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. A parabola bounds the ratio for one atom. Sending an atom outward brings the scaled middle value toward 3/5 without attaining it.](visual_proof/pages/page-3.png)](visual_proof/finite.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Equal relative allowances meet at the scaled estimate 15/17. The rule for all readings has worst error 8/17.](visual_proof/pages/page-4.png)](visual_proof/finite.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Reciprocal scaled data stay in the finite cone and in the common reply box. Mixing toward one gives legal witnesses.](visual_proof/pages/page-5.png)](visual_proof/finite.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. A supporting plane bounds the target. Differentiating a reciprocal path from the contact point gives the reverse bound.](visual_proof/pages/page-6.png)](visual_proof/finite.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Reversing noise signs supplies the squared contact factors. The reference law fixes one legal list for every target.](visual_proof/pages/page-7.png)](visual_proof/finite.pdf)

</details>

## Check the rule on the opening pair

Use the two coefficients 5/8 from the parabola bound on Plate 2. Both are positive, so the left column on Plate 6 gives each scaled reading a weight of (5/8) × (1 − 8/17) ÷ (1 − 7/25) = 125/272. Divide the scaled prediction by two to return to the raw target at 4.

## Build

From this directory, run `make -C visual_proof check` for an isolated three-pass rebuild and byte comparison of the PDF and all seven page images. Run `make -C visual_proof update` to refresh them after source edits. Both use the repository's pinned TeX environment.
