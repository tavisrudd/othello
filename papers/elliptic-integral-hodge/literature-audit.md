# Literature audit

**Status: audited for v1.** The accepted audit for this paper is
`notes/C1314/literature-audit-paper-a.md` (run 2026-12-02), which follows
`notes/literature-audit-conventions.md` and owns the verdicts, the source
records with read depths, the screened sets, the forward-citation closure, the
search log and the coverage statement. Its proposed ledger rows A1 to A6 are
merged into `claim-proof-novelty-ledger.md` as novelty rows N1 to N6, and the
manuscript quotes those rows only.

Read depth of that audit: two sources at full text (the later Liu Zenodo
record and rStation 136 version 2); every other source partial, secondary or
metadata only. MathSciNet and Google Scholar were NOT COVERED, so every
novelty sentence keeps "to our knowledge" and names its scope.

Not audited: the four-curve all-powers theorem (`thm:four-curve-powers`), the
balancing and principal-minor lemmas taken separately, and the material moved
to the separate note on abelian varieties with complex multiplication (item 4
below and search 7).

The remainder of this file is the pre-audit skeleton, kept as a record of the
searches that the C1314 audit did not close.

## What the deliverable needs

The paper's claims depend on the absence of prior work in four places:

1. the integral Hodge conjecture in codimension two and three on arbitrary
   products of complex elliptic curves, and all degrees through seven non-CM
   repeats (ledger row A1);
2. the three-leaf criterion and divisor generation for one CM class with
   unequal conductors (A7, A8);
3. generators of unbounded order at one fixed prime (A10, A11);
4. the content of the permanent form as the invariant governing top divisor
   products with real or complex multiplication (C1, C2). This item moves
   with the CM section if that section becomes a separate note.

The correspondence-closure lemma (A14) is presented as a lemma, possibly
folklore; it needs a search before any statement about it.

## Sources consulted so far

Read depths and hashes are copied from the two existing records and were not
re-verified for this skeleton: the internal referee's spot check
(`notes/C1311/report--fable-review.org`, "Novelty and prior work") and the
targeted audit (`notes/C1311/report--fourier-priority-audit.org`, "Sources and
search coverage"). Those records own the verdicts; this table is a pointer.

| Source                                         | Read depth and passages                                          | Cache key and SHA-256                                                                                       |
|------------------------------------------------|------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Beckmann–de Gaay Fortman (published)           | partial: Theorem 1.1, product remark, Lemma 3.2(ii), Theorem 3.8 | `10.1112/S0010437X23007133`, `f866906d17ba67a72ab6e03786df6caa4ce440e96fec0e2136e133ed4c60afca`             |
| Moonen–Polishchuk (arXiv v1)                   | partial: introduction, Theorem 1.6, §3.11                        | `arXiv:0904.3995`, `ecb7b3882c96609b1c66f8012fd1adc9dd61a82c936c7fbecd17f097192007c4`                       |
| Kahn (arXiv v2)                                | partial: Theorem 1.2, Corollaries 1.3–1.4                        | `arXiv:2602.11135`, `7a3c5abca22e76dbfe4d7ff8b72410b7e40c10243ad025bba3d94693f36ae883`                      |
| Integral aspects of Fourier duality (preprint) | partial: abstract and §5 heading                                 | `arXiv:2407.06184`, `d752ca6cd70dd401c586148e627c25dd4868ef19946aaa17f8d063bc8c842f6e`                      |
| Scavia–Suzuki (arXiv v2)                       | partial: abstract, Theorem 1.1                                   | `arXiv:2507.09821`, `56dad8d0137d146439109273591157a6660eda49d570bc640f53b1d25e6bdb9f`                      |
| Grabowski (2004 thesis, scan)                  | partial: §3.1, Propositions 3.1.5, 3.1.8, Corollary 3.1.9        | `grabowski:2004-thesis`, `7f27dbf958a6e6d4489ad648442840835979c676927ff94fec5af1c119e3c1f1`                 |
| Liu (Zenodo v1, unrefereed)                    | partial: Theorem 1.1, §§3–5                                      | `10.5281/zenodo.21778251`, `758eb88d8aa84f2b7ee89e852a6991058074279079a5f74e99cb8c45de3cfafa`               |
| rStation 136 (version 2 Markdown, unrefereed)  | partial: Theorem 3.1, Propositions 5.1–5.2, Question 5.3         | shared cache `rstation-hodge-136-v2.md`, `1e594344ea202a50f8f5b591d4a2932606960529309425b77e1e38dd5547469c` |
| Voisin (arXiv version)                         | partial: Theorems 1.6–1.7                                        | `arXiv:1407.7261`, `514e5634d920f4b8e9c6797f3de5ad34afea65624ba23cc764d329ebcdd2c4e4`                       |
| Engel–de Gaay Fortman–Schreieder (arXiv v3)    | abstract/metadata only for this paper; keyword search in C1313   | `arXiv:2507.15704`, `f0284c8249c07ab5e3d9e5e49504662fad26de205563ab5a48aea27e742741ee`                      |
| Milne, Lefschetz classes (author's copy)       | abstract/metadata only: cached, not reread                       | `10.1215/S0012-7094-99-09620-5`, `28ae245e58748438b7070680cac83f8b2f695c43f1643b59cde21eb94077fe53`         |
| Imai, Hodge groups                             | partial: proposition in §2 and p. 370 (per the quartet report)   | not cached; DOI `10.2996/kmj/1138847263`                                                                    |
| Totaro on threefolds                           | secondary only: named by the referee from a search snippet       | not cached                                                                                                  |
| Murota, valuated matroid intersection          | abstract/metadata only                                           | not cached; DOI `10.1137/S0895480195279994`                                                                 |
| Dolgachev–Ortland, Astérisque 165 (v1.1)       | partial: I Ex. 3; III §1, Ex. 4; VI pp. 106–107                  | `numdam:AST_1988__165__1_0`, `626be0941d2b1fb0fa983bffd29d67228fe44d5b367073bed6f59ff7ac25fee0`             |
| Butkovič, Max-linear Systems (v1.1)            | partial (Jan 2010 draft): §1.6.1–1.6.2                           | `bham:butkovic-max-linear-systems-draft-2010`, `eb0097f9e09ade56f9d9fea122c5917cb18c03f95b7a`…              |
| OpenAI catalog 032 and 054 (pinned commit)     | partial: introductions and Theorem 1.1 of each                   | `catalog:openai-032-3344da59`, `catalog:openai-054-3344da59`; hashes in the Fourier audit                   |

For the CM section the quick check in
`notes/C1313/report--trace-ideal-threshold.org` (anchor `literature`) lists
its own sources and read depths (Bauer–Bornträger, Sreekantan, Bainbridge,
Grieve, Prasad–Rajkumar–Reddy, and three keyword-only reads). It was a
delegated search whose verbatim queries are not in the report.

## Searches still required

1. Full-text reads, with sections recorded: Beckmann–de Gaay Fortman;
   Grabowski; Totaro; Engel–de Gaay Fortman–Schreieder; Moonen–Polishchuk;
   Milne; Imai; Liu; rStation 136.
2. Forward-citation closure on Beckmann–de Gaay Fortman and
   Moonen–Polishchuk from OpenAlex, Crossref and Semantic Scholar, counts
   recorded separately, largest set screened at abstract level. Existing
   counts (titles only): 13 / 6 / 7 and 19 / 9 / 19; see the Fourier audit.
   Seeds by pinned identifier.
3. Forward and backward closure on Grabowski and on Totaro once identified.
4. zbMATH Open queries beyond the single one recorded
   (`ti:"integral Hodge" & any:"elliptic curves"`, one hit): integral Hodge
   classes on abelian varieties isogenous to products; divided powers and
   integral Fourier transform in codimension two; Hodge classes on powers of
   elliptic curves; Néron–Severi and intersection forms with real
   multiplication.
5. arXiv listing search for 2025–2026 preprints on the integral Hodge
   conjecture for abelian varieties (the two nearest sources are recent and
   unrefereed).
6. A search for the correspondence-closure lemma and for the
   principal-minor lemma (diagonal similarity to an integral matrix;
   valuated matroids).
7. For the CM section: van der Geer, Hirzebruch–van der Geer, Birkenhake–Lange
   Proposition 5.2.3, Mumford §21, Bhargava's factorial papers and the
   fixed-divisor literature; forward citations were not checked.
8. Record the OpenAI catalog comparison (commit `3344da59`) as a screened
   set with its discriminator.

## Coverage statement

- MathSciNet: NOT COVERED (no institutional access from agent sessions).
  Every claim it would gate stays without a "to our knowledge" sentence.
- Google Scholar: not covered (blocks automated access).
- Searched and found nothing: nothing yet at audit standard. The existing
  title-level screens license no negative.
- Could not access: Grabowski's scan has no text layer in the cache; it was
  read through a searchable rendering.

## Closing checklist (to fill when a verdict changes)

Surfaces that repeat a novelty statement and must be updated together:
the manuscript introduction, `claim-proof-novelty-ledger.md`, `README.md`,
`papers/papers-index.md`, `papers/papers-planning.md`, any results snapshot
or public summary. At scaffold time none of them carries a novelty sentence.

After the v1 draft (C1318) the manuscript and the ledger carry the novelty
rows N1 to N7; the ledger's "Surfaces carrying this text" table lists every
surface and its state.
