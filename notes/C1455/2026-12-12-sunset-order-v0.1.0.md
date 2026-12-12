# C1455 · sunset-order v0.1.0

12 December 2026. Local first release prepared at Tavis's request. Scope is the projective order and moment recurrence corollary in `sunset-order`. No algorithms package, later integral group results or unpublished companion dependencies. The proof concerns closed periods with unit powers in dimension two. The conjectured leading coefficient and apparent singularities are separate. No new priority verdict. See `2026-12-12-order-closeout.md` and its source comparisons.

## Deposit confirmed and links updated

Zenodo returned concept DOI [10.5281/zenodo.25128649](https://doi.org/10.5281/zenodo.25128649) and one version [10.5281/zenodo.25128650](https://doi.org/10.5281/zenodo.25128650), v0.1.0 published 2026-12-12. Checked the record and its versions endpoint with size 25. The public GitHub landing page then returned HTTP 200. This supersedes the pre-deposit status below.

Authority 0dac83160, local standalone 38ecee1 tagged v0.1.1, portfolio mirror 2fd332f. This metadata patch leaves the deposited v0.1.0 manuscript and all eight rendered guide images byte-identical. The guide now links to the public repository on every page, verified with Poppler. Its SHA-256 is `64c7a41b07691b3a69e6ac8927d86183446151f8152525cad2431aadb07b9c67`. The source and standalone builds passed, disclosures matched, the exporter audit returned zero findings and verification covered 22 files with content hash `342a916523fd54618a2b94b18bde415dac13293beaf4f2a089fbea0db0a2c40f`. No push or additional deposit by the agent.

## Original local handoff

- Authority `5e1632fca`, standalone `~/src/math-papers/sunset-order`, `main` and lightweight `v0.1.0` both at `f6db426`. Empty destination confirmed before materialization. Export plan 20 scholarly files, zero findings. Export verification 22 files including provenance, SHA-256 of content `06fa854d18e1a5bfe415bb6e9850e31d74482c4ab0cfdcd44004ada2c2d2a0f2`.
- Portfolio `9088977f9`, corresponding local summary commit `dc85ae7`. The 45 headings, abstract, links, and matching authority/mirror files were checked. Publish the paper before the portfolio. GitHub landing page returned 404. The guide omits live repository links pending a verified destination. The paper README uses relative paths. No remote configured in the new tree, no push, public release or DOI. Add the concept badge and first-release links once confirmed.
- `make check` in the authority and the clean local standalone tree reproduced the manuscript, guide and eight PNGs. The pinned Nix shell emitted a future TeX package deprecation warning. No TeX warning or content mismatch. Recheck with `python3 papers/scripts/export-paper-repos.py verify --root ~/src/math-papers/sunset-order`.
- PDF SHA-256 for `sunset-order.pdf` is `2533fff692cf4681a027f247090a8e7908f9e87447c1738707ee40d63256f1c4`, for `visual_proof/sunset-guide.pdf` it is `f526c9efc1d002f84d8b746fac7d5608e94d8d55e0eae2018819075bff1868e7`.

## First-release style and review record

- Stylistic model and governing principles. The opening four-edge example distinguishes equal masses from equal signed sums. The theorem states the multiplicity count before the proof. The last table returns to the count.
- Layered exposition. A reader of planar walks can proceed from §4 to §7. A period reader needs the passage from one cycle to all cycles in §§5–6. The rank diagram and seven plates correspond to those two paths.
- Abstract and introduction. The exact order question, all positive masses, unrestricted eventual recurrence and closed-period boundary are explicit. The README lede and abstract match after conversion of inline notation. No unassigned DOI, internal details or administration in public text. AI blocks compared verbatim against `skewness-distribution` and license bytes matched. The author's attestation remains his.
- Theorem and proof architecture. Checked the formula, generic fibre, absence of additional spatial poles, rank diagram and moment quantifiers. The principal-parts paragraph now explains the dimension lost per Jordan chain. The restriction paragraph identifies why the exceptional divisors miss the open complement.
- Computational and formal evidence. The proof is by hand. Build verification concerns file identity. No Lean or numerical certificate claimed.
- Literature, terminology and notation. Retain the order-only comparison to equation (4.6), adjacent multivariable counts and sources in the earlier reading notes. Title case, month and year, and symbols match across both guides and paper.
- Figures, tables and exact data. Cover and seven plates examined in colour and grayscale by the visual worker. The README embeds the eight images with specific descriptions. Checked manuscript pagination and table placement after the final changes.
- Sentence discipline and conclusion. The opening now specifies that the unbalanced example still has equal signed sums. The mathematical text ends with a comparison of multiplicity patterns.
- Revision and review. Earlier cold reports recorded in the closeout. Two additional independent, PDF-only journal-style blind comparisons chose the public candidate over the private version. The specialist reported 85% confidence and accessibility 9/10, the adjacent reader 90% and 8/10. Both recommended minor revisions. Applied the reader route, Jordan-chain explanation, distinction among collisions, and no-additional-spatial-poles wording. No external referee decision is implied.

## Mystery ledger · ej + tt

This release work opened no new mathematical question. The signed-sum distinction is explicit in both the example and theorem. No inference about apparent factors or an inhomogeneous chain integral was added. The only packaging follow-up is confirming the public destination and DOI metadata.
