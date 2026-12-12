# sunset-monodromy · v0.1.0 local release

12 December 2026 · C1463 · approved separate working notes for arithmetic geometers and Feynman-period specialists. Tavis controls publication.

## Mathematical scope and dependency audit

Two manuscripts on closed periods with fixed positive masses in two dimensions. The first proves full complex Zariski closure for $n\ge3$ and finite index under sufficient separation hypotheses, including compatible partitions as in Theorem 7.1. The second requires odd $n\ge3$ and distinct subset sums. The five-edge membership level is 48. Neither affine monodromy of the uncut integral nor algorithms enter this export.

* Frozen private derivations at `0a2fadbfb4e7`, C1458 and C1459. See `notes/main/2026-12-12-sunset-a-review.md` for the returned report, its exact snapshot and resolutions. The proof and source records remain under `notes/C1458/2026-12-12-arithmeticity-{comparison,closeout}.md`, `notes/C1459/2026-12-12-comparison.md` and `notes/C1459/2026-12-12-congruence-closeout.md`. Use those reading-depth qualifications. No new priority assertion or independent verification of every cited paper.
* Public input [sunset-order v0.2.0](https://doi.org/10.5281/zenodo.25130889) supplies Theorem 1.1 and the counts in §2, Proposition 5.1 and its resolution charts in §5, and the top Hodge line and Gysin comparison in §6. The transport argument in §7 of the integral note also explains why the charts work over varying nonzero grouped coordinates.
* The monodromy weight line is rational. Pullback of the nerve cochain via the simplex barycentre has multiplicity one. Intersection with the other cycle proves primitivity. In the congruence note Part I §2, normality gives the sphere conjugates in the momentum image. The other containment uses Goto 5.2, chamber transport and transversality. Part I §6 uses Bass–Milnor–Serre 14.1 with the real place and symplectic rank at least two. Lattice rank two is handled separately. C1459 generator and CSP source checks are the underlying primary-source records.

## Editorial and evidence checks

1. Openings lead from varying momentum to the sphere pairing, arithmeticity, then membership. The five-edge example distinguishes lattice index, group index and level.
2. The dependency and proof paragraphs in the second opening explain why auxiliary mass turns occur and why one must return to full homology. Future journal revision should further unpack its first dense algebra page.
3. Checked scope against the two private arguments. Kept the all-positive, compatible-partition and distinct-subset-sum claims separate. Removed private source references in favor of the public theorem locators.
4. Clean pinned build and local mirror replay of `make check` reproduce the two manuscripts (21 and 14 pages), both guides and 18 PNGs. The Nix warning concerns a future TeX scheme deprecation. No computed theorem depends on this build or an experiment.
5. Fresh Astra journal referee at `2f78ed57e353` read both notes and all three included parts. Minor revision, no blocking defect. The report identified the passage from a fixed pencil to a discrete subgroup as the principal contribution and treated external theorems as inputs.
6. Addressed every comment. Made the barycentre degree explicit, displayed $(g-I)L_2^\vee\subseteq8\Lambda_2\subseteq4L_2$, corrected §§10–11 to distinguish the three-singleton step from completion of the proof, clarified the rank-two exception and added the roadmap.
7. Blind frozen openings X (release revision) versus Y (private), before final minor corrections. Specialist confidence X/Y 9.2/8.9 and 9.4/8.0. Adjacent physicist accessibility 9/8.5 and 8/6.5. Both chose X in both cases. Retained the modulo-48 preview and fuller chamber argument.
8. Guides trace the crossing and index argument, then the two local obstructions. README uses the separated list 1, 2, 4, 8, 16. Checked 18 image references, both guide links, manuscript links, license and exact standard disclosure in all three texts.
9. Compared openings and rendered page layouts. Removed a forced break after a short spill onto page two of the second note and kept the first bibliography together. No venue-specific submission pass yet.

## Local handoff

Authority `0559bfc789b1160c398c76ac9fae81d921ab07cf`. Export plan 37 payload files, audit zero findings. Manifest and provenance bring the verified mirror to 39 files. Content SHA-256 `6920085af55c63f3483347157db68ddcdc45b82025899b3ca5c59f834a1a13af`. All four PDFs compare byte for byte. Mirror `~/src/math-papers/sunset-monodromy`, local tag `v0.1.0` at `048266e3d3646c5a420278645cdc33bafe6b3561`. Portfolio `9dab16866` and summary mirror `4c7d4e0`, 47 manuscripts. Publish the main repository before the summary links. No push, public release or DOI by the agent.

## Mystery ledger · ej + tt

* Settled for five edges. The sphere index 192 measures an additive defect. The ambient membership level 48 comes from 16 and 3. The winding has order 24 modulo the sphere subgroup but only 6 on the discriminant. The resulting kernel of order four explains why the latter test alone fails.
* Open. Which further collisions preserve arithmeticity? The compatibility criterion suffices but gives no converse. Seven-edge exact least level still needs its own ambient lattice analysis. Neither issue is needed for the present claims.
* No incidental discovery outside the planned review. The new private Packet V computation questions go to C1445, independently of this release.
