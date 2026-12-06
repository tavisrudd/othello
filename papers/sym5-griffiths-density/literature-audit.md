# Literature record: infinite-dimensional symmetric-fifth Griffiths groups for almost all elliptic curves

**Scope, 6 December 2026.** This file records the read depth of every source the manuscript cites,
per `notes/literature-audit-conventions.md`. The novelty and pre-emption audit for this paper is
`notes/C1375/literature-audit.md` in the source repository (the "C1375 audit"); its verdicts, its
coverage statement (MathSciNet NOT COVERED) and its recommended ledger rows are adopted unchanged
in `claim-ledger.md`. The manuscript contains no novelty or priority sentence.

Of the **22 external works** cited, **none was read at full text**: 11 partial, 3 review only,
7 secondary only, 1 not read beyond a citation by name. The two companion manuscripts are internal.

## Read in this task

1. **Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent.
   Math. 15 (1972) 259–331** (`Serre`). `partial`: p. 259, statement (1) of the Introduction, read
   from the page image of the cached GDZ scan (the text layer is empty): for `K` a number field and
   `E/K` without complex multiplication, the index of `φ_n(G)` in `GL_2(Z/nZ)` is bounded by a
   constant depending only on `E` and `K`. Cache `10.1007/BF01405076`, SHA-256
   `93970ed93730194af8bed0f1f59d29cbed061d20f34f4bcffc079ad8aedf01d5` (the key's DOI is mis-keyed;
   the BibTeX DOI `10.1007/BF01405086` is carried from the tower paper's record).
2. **Serre, *Quelques applications du théorème de densité de Chebotarev*, Publ. Math. IHÉS 54
   (1981) 123–201** (`SerreChebotarev`). `partial`: §2.1 (Théorème 1 and the definition of density
   that follows it), from the text layer of the Numdam PDF, fetched for this task. Bibliographic
   data from the Numdam cover page. Cache `numdam:PMIHES_1981__54__123_0`, SHA-256
   `bfcda9821742b02801e4f1264750aebeb656141fbd53fb61b8662333e1491830`. Used for natural density of
   primes with Frobenius in a conjugacy class.
3. **Companion manuscripts (internal).** `RuddSelmer`, version v0.6.0, Git commit `0fb7435d…`
   (`~/src/math-papers/sym5-fano-selmer`): `partial`, §3 opening through the statement of Theorem
   3.2, and Lemmas 3.7–3.8, Proposition 3.9 and Tables 2–3 with their proofs, read in this task;
   other pinpoints as recorded in the tower paper's audit. `RuddTower`, the version at
   doi:10.5281/zenodo.24886193, Git commit `77a05961…`: `partial`, the statements of Lemma 3.4,
   Proposition 3.7 and Lemma 3.8 in the text layer of that PDF, compared with the current sources.

## Reused from earlier records (no new reading)

From the C1375 audit (`notes/C1375/literature-audit.md`), items and depths as recorded there:
`ShnidmanSweeting` (P1, `partial`; the two sentences quoted in the manuscript are the ones quoted
in that audit), `EllenbergLoganSrinivasan` (P2, `partial`), `CremonaSadek` (P4, `partial`; read as
arXiv:2003.08454v3, published version not read), `ChoJeong` (P5, `partial`), `SchoenFiniteField`
(P6, `partial`), `Lilienfeldt24` (P7, `partial`, read as arXiv:2107.06731v3), `BuhlerSchoenTop`
(`review only`, zbMATH; the manuscript sentence states only the subject).

From the tower paper's audit (`papers/sym5-griffiths-tower/literature-audit.md`): `Bloch84`
(item 5, `partial`), `Nori89` and `Zelinsky91` (items 10 and 16, `review only`, zbMATH),
`Griffiths69` and `Schoen86` (items 18 and 20, `secondary only`), `SerreLinear` (item 37,
`partial`, §7.4 and §8.1), `SerreTate` (item 39, `partial`, Theorem 1 in the Russian translation;
English original not read), `Jannsen`, `SGA4half`, `AltmanKleiman`, `BLR` (items 25 and 29 and the
selmer audit items cited there, `secondary only`), `Mumford` (no copy reached; cited by name for the
seesaw theorem, without a section number).

`SilvermanAdvanced`: `secondary only`, through *Selmer Rank in a Symmetric Fifth-Power Family*
(`~/src/math-papers/sym5-fano-family`, proof of its CM lemma), which cites Chapter II and Appendix A
for the thirteen rational CM j-invariants; the list used by the verification package is copied
from that proof. Bibliographic data verbatim from that paper's `refs.bib`.

## Not cited

`Brumer92` and Rouse–Sutherland–Zureick-Brown: not cited, per the C1375 audit (Brumer unread; the
RSZB lemma does not bound every 3-adic image). The density statement is proved in the manuscript
(Lemma `lem:sieve`).
