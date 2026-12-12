# C1445 · Bounded literature comparison of the adelic closure

12 December 2026. **Full text read for 1 source** (Fuchs, author PDF).
Nine further PDFs received partial readings. One historical reference is
secondary only. The search returned 408 records across 23 sets, including
duplicates. Journal metadata and earlier access traces are distinguished below.

**Finding.** Fuchs gives an all-moduli **group** theorem in a spin cover
as well as an orbit theorem. Jones and McMurdy give an explicit fibre product
over $S_3$ at **the same primes 3 and 5**. Detinko, Flannery and Hulpke
also report a 3–5 interaction in a congruence image in degree three.
These are direct precedents for parts of the method and structure.
The comparisons below do not identify an equivalent integral representation
or settle priority. No novelty sentence or change of ledger verdict follows.

**Correction.** The earlier agent's assignment limited its writes to this
report. Attributing a cache prohibition to the user was an error. The user
imposed no such restriction. The present audit replaces the uncounted
screen in commit 21d5649fe with a fresh search and direct cache ingests.

## Questions compared

The internal targets are §1 and §§5–7 of
`2026-12-12-adelic-closure.md` (AC), with the local arguments of §§2–4,
and both results in `2026-12-12-ambient-indices.md` (AI). These are private
statements under comparison. This report does not certify their proofs.
Labels in brackets refer to the evidence register. Unless attributed to
the authors, all deductions and scope comparisons are the auditor's.

1. **Which matrices occur together?** AC treats the actual reflections on
   a rank-five lattice and their determinant-one subgroup. Beyond the three
   word signs there is a common permutation, on the scale-one axes at 3
   and the scale-five plane at 5. AC §5 identifies the entire common
   quotient as $C_2^2\times S_3$. The assertion includes the exclusion of
   further identifications at higher powers. At 7 the radical line matters.
2. **Which index?** AC §6 counts the simultaneous matrix image. AC §7
   tests membership of a global integral isometry at level 30 and gives
   index 480. AI compares reductions of the global integral group and
   monodromy at *each* $N>1$, obtaining
   $2^{S_N-R_N}5^{[5\mid N]}3^{[15\mid N]}$. Here the ranks count visible
   binary characters in the two groups. The special-orthogonal comparison
   has the exception at 2 alone (index two instead of one at $N=2$).
   A local product, the group preserving a possibly singular form over
   $\mathbf Z/N$, and the reduction of $O(L)$ are different candidates
   for the denominator in an image-density calculation.
3. **Which solvable quotient?** AI claims that the maximal prosolvable
   quotient of each congruence completion is its joint projection at 3
   and 5. This concerns continuous finite solvable quotients of the
   completion. It leaves abstract finite quotients outside the congruence
   system untouched.

## Fuchs's exact comparison [F]

**The matrices being reduced.** In §1.1, (1.2) and Lemma 1.6 the
Apollonian group $A$ has four involutory generators on the Descartes
form of signature $(3,1)$. In §2.1, Lemmas 2.2–2.3 and (2.5)–(2.6),
Fuchs changes variables over $\mathbf Z[1/2]$ and works with lifts
$\pm\gamma_i$ in $\mathrm{SL}_2(\mathcal O)$, $\mathcal O=\mathbf Z[i]$.
Write $\Delta$ for her $\Gamma$, to avoid confusion with AC. The map
$s\circ\rho$ takes these lifts onto $\widetilde A=A\cap SO_Q(\mathbf Z)$.
The distinction between the lifts and their projective images matters
even for small finite quotients. Lemma 4.1 recovers $A$ by adjoining
the coset $S_1\widetilde A$.

**The group theorem.** Proposition 2.5 and Lemmas 2.7–2.8 treat residual
images, including the issue of a graph between the two split factors.
Lemma 3.2 treats lifting away from 2 and 3. For $d=2^n3^m d'$ with
$(d',6)=1$, Theorem 3.5, (3.3), p. 17, states the following product
(omit absent factors). Here $\Delta_b$ denotes reduction modulo $(b)$.

\[
 \Delta_d \simeq \Delta_{2^n}\times\Delta_{3^m}
 \times\!\!\prod_{\substack{p^a\parallel d'\\p\equiv1\pmod4}}
       \mathrm{SL}_2(\mathbf Z/p^a)^2
 \times\!\!\prod_{\substack{q^b\parallel d'\\q\equiv3\pmod4}}
       \mathrm{SL}_2(\mathcal O/(q^b)).
\]

* Lemma 3.3(i)–(iii) gives order 2 modulo 2, an abelian group of
  order 8 modulo 4, and the full successive ambient kernels from
  $2^{n-1}$ to $2^n$ for $n\ge4$. The statement leaves the image at 8
  as a finite input. It does not give full lifting from 4 to 8.
* Lemma 3.3(iv)–(v) gives $\Delta_3/Z(\Delta_3)\simeq A_5$ and the
  full successive kernels from $3^{m-1}$ to $3^m$ for $m\ge2$.
  Lemma 3.4 separates the two exceptional towers. This is already
  simultaneous matrix information in the covering representation.
* For odd moduli the map back is available directly. Fuchs explicitly
  warns after Lemma 2.3 and at (4.3) about the denominator at two.
  In the proof of Lemma 4.4, (4.10)–(4.11), she also asserts a product
  for the even-word group with good factors written as $SO_Q$.
  The spin theorem alone does not justify replacing a spin image by
  every special isometry. For instance at 5 the covering factor has
  order $120^2$ and kills at least the diagonal $\{\pm I\}$ under the
  spin map. The split four-dimensional special orthogonal group has
  order $5^2(5^2-1)^2=14400$ (the Descartes determinant is $-16$,
  a square at 5). Thus the displayed full-$SO$ reading would already
  be too large at 5. Keep (3.3) in its stated covering group.

**The orbit theorem.** Theorem 1.4(i)–(v) and Lemmas 4.2–4.4 describe
primitive quadruple orbits. They separate the prime powers, give the
primitive cone at good primes and inverse images from 3 and 8 at the
exceptional primes, using the liftable cone (4.3) at two. The same
orbit can be reached by different matrices in a stabilizer coset.
Even a full product of these orbits does not determine a matrix index.
In particular 24 here controls orbit data. It is no analogue of a proved
*least integral matrix level* without an additional argument.

**Caution on the author file.** I checked p. 16, (3.1), visually in the
PDF. It prints 520 and 738. For the indicated successive ambient kernels
the determinant condition on $1+p^{n-1}X$ is trace zero modulo $p$.
Three entries vary freely over $\mathcal O/(p)$ of size $p^2$, giving
$2^6=64$ and $3^6=729$. The printed numbers cannot serve as verification
of the base steps. Also the argument for Lemma 3.4 appeals to disjoint
composition factors. With the signed lifts, $-I$ survives modulo 3,
so a central factor of order two must be accounted for. A common
*quotient* is the relevant test. These checks concern the accessible
version. They leave the published proof and the truth of the product
statement separate questions. Cite the stated theorem as a comparison only.

## The two 3–5 comparisons

**Jones and McMurdy [J].** Their (3)–(4) and Theorem 1.7 include
$G_{15}$ among the maximal genus-zero nonabelian entanglement groups
up to conjugacy. The modular curve is defined over
$\mathbf Q(\sqrt{-15})$. Section 4.4 exhibits the reduction as
\[
 \mathrm{GL}_2(\mathbf F_3)\times_{S_3} E_{S_4}(5),
\]
where §4.3 identifies the second factor as the inverse image in
$\mathrm{GL}_2(\mathbf F_5)$ of an $S_4$ in $\mathrm{PGL}_2(\mathbf F_5)$.
That inverse image has index five.
Both maps onto $S_3$ are surjective. Theorem 1.7 describes the
intersection of division fields under its stated image hypotheses.

Here is the precise overlap. For either pair of surjections to $S_3$,
requiring equal permutations costs index six in the product. Requiring
only equal signs costs two, leaving **exactly three** after sign matching.
Thus even this residual factor has a direct group-theoretic comparator.
The two index-five phenomena require care. In [J] the map to $S_3$ on
the 5-side comes from the exceptional projective $S_4$. In AC the missing
factor five comes from the signed permutations in the **ternary** space,
while the matching $S_3$ comes from the **other**, binary space. AC §5
specifically rules out an additional match through the ternary axes at
5. Identifying the two examples just from the primes, indices and abstract
quotient would lose that distinction. [J] also does not supply the two
extra common binary characters of AC's full quotient.

**Detinko, Flannery and Hulpke [A, D, M].** [A] §4.1 explains how the
level of the arithmetic closure enters all congruence images for dense
subgroups of $\mathrm{SL}_n(\mathbf Z)$, $n>2$. It separates a full
factor coprime to the level and works with a finite quotient for the
remaining information. The worked example on p. 9 and §4.2.1, Table 1,
row $k=7$, concern $\rho_7(F)$ for the two-generator subgroup of the
figure-eight knot group. The authors give level $3^4\cdot5\cdot19$,
a separate $\mathrm{PSL}_2(19)$ factor and a shared $3.3$ in the images
at 3 and 5. Their composition notation records two factors of order
three. They qualify the identification with the elementary abelian
group. It would be incorrect to turn this into an $S_3$ assertion.

[D] and [M] both give the prime procedure in Proposition 4.1. [D] §1
and §5 point back to [A] for composite moduli. These results depend
on density in the indicated special linear group. AC's even subgroup
preserves a fixed quadratic form and lies in a proper algebraic subgroup
of $\mathrm{SL}_5$. AI also records an important difference in the
ambient arithmetic. Even for a prime outside 30 the relative index can
detect rational spinor classes, for example when 3 and 5 are squares
and $-1$ is a nonsquare at $p>7$. The test for membership of a single
integral isometry at level 30 does not remove those characters from
the separate reductions of the integral group.

## Other comparisons and exclusions

* **Rank five [K, G].** Kontorovich's (2.5)–(2.8) give the Soddy
  form $3\sum b_i^2-(\sum b_i)^2$, its five reflections and the bend
  orbit. His Theorem 1.6 concerns sufficiently large admissible bends.
  Lemma 3.21, (3.22), identifies a congruence subgroup in a sphere
  stabilizer, with both off-diagonal entries zero modulo the prime
  over 3 in the Eisenstein integers. The index 12 there is in
  $\mathrm{PSL}_2$ of those integers. For the relations cited on p. 9,
  credit [G] Theorem 5.1. The involutions satisfy $(S_jS_k)^3=1$
  for every distinct pair. Consequently all five coincide in the
  abelianization, which is $C_2$ by determinant. AC §1 gives $C_2^3$.
  This excludes even abstract isomorphism of these two full reflection
  groups, hence integral conjugacy. It says nothing about commensurability.
* **Thinness [B].** Theorems 1.3–1.4 concern sufficiently long initial
  segments of the Vinberg algorithm on a nonreflective Lorentzian
  lattice with nontrivial reflection subgroup, and containment of thin
  hyperbolic reflection groups in suitable such finitely generated
  reflection groups (the containment allows reflective lattices too).
  Neither containment nor infinite index computes the congruence
  closure. No identification of a Vinberg segment for AC is assumed.
* **Transvections [I, Ei].** AC §4's $E_u(h)$ is [I] §3.1, Lemma 3.1,
  (4), with $e=u$, $a=h$ and half norm $Q(h)=(h,h)/2$. Addition of
  parameters is (5), integrality is addressed in (10). Credit the
  classical construction separately from AC's supported generation
  and integral witnesses. [I] Theorem 1.7 on abelianizations requires
  two hyperbolic planes and local ranks at least six at 2 and five at
  3. Rank five alone precludes the dyadic hypothesis. Its groups and
  hypotheses cannot be substituted for AI's supported kernels.
* **Solvable quotients [T].** Theorem 2.1 assumes both the subgroup
  and its normal subgroup project onto every factor. Corollary 2.3
  gives nilpotency of class at most $n-1$ for solvable quotients of a
  subdirect product of $n$ perfect groups. This need not make the
  quotient trivial. AI needs actual independent supported groups with
  perfect finite images, including the last derived subgroup in the
  dyadic argument. Their direct product dies in a finite solvable
  quotient. The whole simultaneous image has nonperfect exceptional
  factors and already maps onto the solvable nonnilpotent $S_3$.
  Even on imposing $d=0$, AC's $C_2^2\times S_3$ still projects onto
  $S_3$ since $x+y$ can realize either permutation parity. Thus the
  distinction applies to both groups.

## Evidence register

Read depths apply to the specified PDFs only. Each was a shared-cache
miss under the key shown before direct download. All ten were ingested
with litcache and read using Poppler text extraction from the same bytes.
The numerical display in [F] was also rendered from the PDF. No OCR scan
set was used. SHA-256 values identify the versions actually compared.
The arXiv links give the download endpoints, which may move to a later
version. The arXiv stamps and file hashes fix the revisions here.

* **[F] full text** — Elena Fuchs, *Strong approximation in the Apollonian group*.
  [author PDF](https://www.math.ucdavis.edu/~efuchs/FuchsStrongApprox.pdf), 24 pages, no revision identifier established. Read §§1–4 through the conclusion, especially pp. 9–10, 11–17 and 18–23.
  Journal of Number Theory **131** (12), 2282–2302 (2011), [DOI 10.1016/j.jnt.2011.05.010](https://doi.org/10.1016/j.jnt.2011.05.010).
  Cache `10.1016/j.jnt.2011.05.010` · SHA-256
  `79b93dd2455cc2becd96c8545aab4216d673567f8d390f2f716b4d6a55fc665e`.

* **[J] partial** — Nathan Jones, Ken McMurdy, *Elliptic curves with non-abelian entanglements*.
  [arXiv v1, 20 Aug 2020](https://arxiv.org/pdf/2008.09087). Read §1 from Definition 1.6 through Theorem 1.7, including (3)–(6), opening of §4.3 and §4.4 through the quadratic subfields just before Theorem 4.9.
  [New York Journal of Mathematics **28**, 182–229 (2022)](https://nyjm.albany.edu/j/2022/28-9.html).
  Cache `arXiv:2008.09087` · SHA-256
  `1df7e49d3eb413dcda91fd113bdeb6fdd2d3bf15148c6f3b62fd5d18d428a2fc`.

* **[A] partial** — A. S. Detinko, D. L. Flannery, A. Hulpke, *Algorithms for experimenting with Zariski dense subgroups*.
  [arXiv v3, 7 May 2019](https://arxiv.org/pdf/1711.02147). Read §4.1, pp. 8–9, and §4.2.1 up to Table 1, plus its headings and row $k=7$.
  Experimental Mathematics **29** (3), 296–305 (2020), [DOI 10.1080/10586458.2018.1466217](https://doi.org/10.1080/10586458.2018.1466217).
  Cache `arXiv:1711.02147` · SHA-256
  `c36feecebec4fbd1d4d6391b5fa8d9349d03e4bccfa7c152ace5c9ffe88f2e0d`.

* **[D] partial** — A. S. Detinko, D. L. Flannery, A. Hulpke, *The strong approximation theorem and computing with linear groups*.
  [arXiv v1, 7 May 2019](https://arxiv.org/pdf/1905.02683). Read §1 opening, §4 main procedure and Proposition 4.1, opening of §5 and reference [4].
  Journal of Algebra **529**, 536–549 (2019), [DOI 10.1016/j.jalgebra.2019.04.011](https://doi.org/10.1016/j.jalgebra.2019.04.011).
  Cache `arXiv:1905.02683` · SHA-256
  `cd3ca2451b844099878617299ce8502ccb8146183acfa6130456c27d5adeebc7`.

* **[M] partial** — A. S. Detinko, D. L. Flannery, A. Hulpke, *Computing Congruence Quotients of Zariski Dense Subgroups*.
  [Oberwolfach Preprints 2018-22](https://publications.mfo.de/handle/mfo/1389), DOI 10.14760/OWP-2018-22. Read abstract, §1 opening and §4 main procedure through the statement of Proposition 4.1.
  Cache `10.14760/OWP-2018-22` · SHA-256
  `8228948073b6c2cd09ff18eb697b5b63b15a5fc52a52449b7fa520203e11bb82`.

* **[K] partial** — Alex Kontorovich, *The local-global principle for integral Soddy sphere packings*.
  [arXiv v2, 15 Jun 2017](https://arxiv.org/pdf/1208.5441). Read Theorem 1.6, Theorem 2.3 and (2.5), matrices (2.6) through the discussion of (2.9), §3 opening, Eisenstein notation around (3.11) and (3.18), index paragraph through Lemma 3.21 and its proof, reference [GLM+06].
  Journal of Modern Dynamics **15**, 209–236 (2019), [DOI 10.3934/jmd.2019019](https://doi.org/10.3934/jmd.2019019).
  Cache `arXiv:1208.5441` · SHA-256
  `4435d5c7e93eba5d0d835897893553e82084d78169cea6658f34fd584f71ab25`.

* **[G] partial** — Ronald L. Graham, Jeffrey C. Lagarias, Colin L. Mallows, Allan R. Wilks, Catherine H. Yan, *Apollonian Circle Packings: Geometry and Group Theory III. Higher Dimensions*.
  [arXiv v4, 11 Mar 2005](https://arxiv.org/pdf/math/0010324). Read Theorem 5.1, (5.1) and start of proof.
  Discrete & Computational Geometry **35** (1), 37–72 (2006), bibliographic data from [K] reference [GLM+06].
  Cache `arXiv:math/0010324` · SHA-256
  `89c2fc279ef13dae345bc10d09d5882aa7f8abd38dd0ba0cc451baf6e87a1ead`.

* **[B] partial** — Nikolay Bogachev, Alexander Kolpakov, *Thin hyperbolic reflection groups*.
  [arXiv v4, 17 Jan 2024](https://arxiv.org/pdf/2112.14642). Read §1 definition of the initial segments, statements and intervening discussion of Theorems 1.3–1.4.
  Bulletin of the London Mathematical Society **57** (8), 2498–2508 (2025), [DOI 10.1112/blms.70108](https://doi.org/10.1112/blms.70108).
  Cache `arXiv:2112.14642` · SHA-256
  `add5264cbf3bead7eddf96cc5af0e5599549fdf1b0a8265fc99bf626cbf33941`.

* **[I] partial** — V. Gritsenko, K. Hulek, G.K. Sankaran, *Abelianisation of orthogonal groups and the fundamental group of modular varieties*.
  [arXiv v1, 9 Oct 2008 (title page also prints 28 May 2018)](https://arxiv.org/pdf/0810.1614). Read Theorem 1.1 and definition following it, Theorem 1.7 and following attribution, §3.1 through (10) and the Clifford description, bibliography [Ei].
  Journal of Algebra **322** (2), 463–478 (2009), [DOI 10.1016/j.jalgebra.2009.01.037](https://doi.org/10.1016/j.jalgebra.2009.01.037).
  Cache `arXiv:0810.1614` · SHA-256
  `c4f8746902674ea88c53cd4d50e855dacdd924df6a606c8a170356c8529479fd`.

* **[T] partial** — Keith Kearnes, Peter Mayr, Nik Ruškuc, *Solvable quotients of subdirect products of perfect groups are nilpotent*.
  [arXiv v4, 24 Sep 2020](https://arxiv.org/pdf/1804.02999). Read opening of §1, Theorem 2.1 and Corollary 2.3 with proofs, opening paragraph of §3.
  Bulletin of the London Mathematical Society **50** (6), 1016–1026 (2018), [DOI 10.1112/blms.12196](https://doi.org/10.1112/blms.12196).
  Cache `arXiv:1804.02999` · SHA-256
  `813ed1d9179fd73ba2f3db6503816cc7b5c6648ce2f803cf862a6a012c7fa348`.

* **[Ei] secondary only** — M. Eichler, *Quadratische Formen und
  orthogonale Gruppen*, Grundlehren 63, Springer-Verlag, Berlin–New York
  (1952). Attribution through [I] (partial), immediately after Theorem
  1.7, Lemma 3.1, (4) and bibliography [Ei]. [I] points to §3 of the
  book. No book copy consulted.

**Publication records — abstract/metadata only** for the separate journal
versions of [F], [J], [A], [D], [K], [G], [B], [I] and [T] in this pass.
For [F], [A], [D], [K], [B], [I], [T] I looked up each printed DOI
above as `GET https://api.crossref.org/works/{DOI}` (literal DOI including
slash). Each returned a work record with title and publication fields.
For [K] Crossref returned volume 14. I use 15 from the
[publisher](https://www.aimsciences.org/article/doi/10.3934/jmd.2019019)
and [Rutgers](https://www.researchwithrutgers.org/en/publications/the-local-global-principle-for-integral-soddy-sphere-packings/)
in W1–2. For [J] the journal's U2 record supplies the pagination.
For [G] the journal citation is secondary via [K]. Metadata lookups
are identification aids, separate from PDF reads. No equivalence of
versions is assumed, especially for [T] whose v4 postdates publication.

**Earlier trace, excluded from the new count.** The previous report
recorded [F] **partial** (author PDF, introduction, Theorem 1.4 and
opening of §2), [D] **partial** (unversioned arXiv rendering, introduction
and §4 main procedure) and [B] **partial** (published Wiley HTML, abstract,
introduction, Theorems 1.3–1.4). Its [MaRDI record for F](https://portal.mardi4nfdi.de/wiki/Item%3AQ640861)
was **abstract/metadata only** for identification. Those in-place readings
had no byte records. The new versioned comparisons above stand independently.
The former tentative DOI ending in 2011.06.010 was a failed key lookup
only. Use the 2011.05.010 key for [F].

## Counted search, 12 December 2026

Each row is one independent general-web `web.run` call with one
`search_query` and `response_length="medium"`. No pagination, date
filter or graph expansion. Queries used public titles and subject terms.
No private generators, calculations or note text were transmitted.

I parsed the raw returned strings, counting each title/URL header followed
by a citation marker once, cross-checking the count against the number
of markers. A blank title (V14) counts. Page hits, duplicates and repeated
appearances across rows stay in the denominator. H explicitly returned
“Empty search results” and “No results were found for the provided queries”.
No transport failure was scored as zero.

The **records** column counts all returned entries. I inspected title
prefixes (up to 49 characters), then selected URLs and snippets to
identify exact-image calculations, related reflection representations,
common quotients, orthogonal generators or solvable-quotient bounds.
The **matches** column is a supplementary reproducible topical screen
over every returned title plus a space plus the returned snippet block
(including any tool boilerplate after the marker). The JavaScript test
was exactly

```js
/congruence (closure|images?|quotients?)|strong approximation|entanglement|subdirect product|transvection|reflection group|soddy sphere|higher dimensions|abelianisation of orthogonal|monodromy/i.test(title + " " + snippet)
```

This counts records containing a term, including incidental mentions.
It was not a cutoff for reading. The two totals are 408 and 305.
They count neither distinct works nor papers read.

| Set | Records | Matches | Exact query |
|---|---:|---:|---|
| F | 18 | 18 | `"Strong approximation in the Apollonian group" Fuchs reductions Journal Number Theory` |
| B | 19 | 19 | `"Thin hyperbolic reflection groups" Bogachev Kolpakov arxiv` |
| D | 19 | 19 | `"The strong approximation theorem and computing with linear groups" Detinko` |
| S | 25 | 0 | `"sample skewness" monodromy hyperbolic reflections distribution` |
| O | 25 | 13 | `thin orthogonal reflection groups congruence images prime powers strong approximation spinor norm` |
| C | 20 | 15 | `"congruence closure" thin groups level index monodromy computing` |
| P | 30 | 17 | `Apollonian groups higher dimensions strong approximation reductions modulo prime powers sphere packings` |
| E | 24 | 16 | `nonabelian entanglement adelic images Goursat common quotient S3 elliptic curves` |
| Q | 26 | 9 | `"solvable quotients" congruence quotients thin groups strong approximation` |
| K | 22 | 17 | `Kontorovich "Soddy" strong approximation spheres congruence group` |
| H | 0 | 0 | `site:arxiv.org Detinko "Computing congruence quotients of Zariski dense subgroups"` |
| J | 1 | 1 | `site:arxiv.org "elliptic curves with non-abelian entanglements" S3` |
| T | 5 | 5 | `site:arxiv.org "Solvable quotients of subdirect products of perfect groups"` |
| M | 18 | 17 | `"Computing congruence quotients" Detinko Flannery Hulpke level arxiv` |
| R | 18 | 18 | `"Strong approximation in the Apollonian group" Fuchs erratum correction proof spin reduction` |
| U | 19 | 19 | `"Elliptic curves with non-abelian entanglements" doi Jones McMurdy journal` |
| V | 19 | 19 | `"Solvable quotients of subdirect products of perfect groups are nilpotent" doi` |
| W | 19 | 17 | `"The local-global principle for integral Soddy sphere packings" volume 2019 Kontorovich 209` |
| G | 8 | 8 | `site:arxiv.org Graham Lagarias "Apollonian Circle Packings" "Higher Dimensions" group theory III` |
| L | 20 | 17 | `"strong approximation" "orthogonal groups" thin reflection group explicit congruence images hyperbolic monodromy` |
| N | 22 | 16 | `"congruence images" orthogonal groups hypergeometric monodromy reflection thin groups level index` |
| I | 19 | 19 | `"Abelianisation of orthogonal groups" Eichler Gritsenko arxiv` |
| Y | 12 | 6 | `"skewness-distribution" "monodromy" normal sample skewness` |

**Selection and stop.** The audit retained the earlier three comparators
(F2, D1, B1), followed [D] reference [4] to [A] (also D10 and N11),
checked the related preprint M1–3, and took up K13, G1 (also [K]'s
reference), J1, T1 and I1. [Ei] is attribution only. The other hits
remain at set level. I stopped at those ten PDFs, their indicated
bibliographic checks and the stated secondary attribution. R did not
resolve whether the author file's numerical display was corrected.
H's empty response is especially uninformative given M's positive hits.

## Coverage and closeout

* **Searched.** This is a comparison of the stated passages under the
  specified representations. No result in the passages compared was
  identified as giving AC and AI for this lattice. The screen cannot
  exclude another presentation or an unexamined part of a paper.
* **Access.** All ten intended direct PDFs were obtained. Journal
  counterparts were outside the direct-text selection. The final
  typesetting of [F] in particular remains unchecked. MathSciNet
  **NOT COVERED** (institutional access), Google Scholar **NOT COVERED**
  (automated access restrictions), direct zbMATH Open **NOT COVERED**
  (outside this bounded search). No citing set was enumerated and no
  graph-based negative is drawn. This is insufficient for priority
  or manuscript-bound absence language.
* **Surfaces.** No novelty verdict changed. No manuscript, ledger,
  snapshot, public summary, other audit or card was edited. Any future
  novelty wording belongs first in the owning claim–proof–novelty ledger.

### Mystery ledger · ej + tt

1. **Settled for comparison.** A residual factor three after matching
   signs is forced by a shared $S_3$. [J] even supplies the same prime
   pair. The comparison to make is which local spaces supply that
   quotient and why the other candidate at 5 is excluded.
2. **Settled for one candidate.** [G] rules out the full Soddy group
   by abelianization. The test does not classify other presentations
   or finite-index relatives.
3. **Open.** To use [F] as a proof input would require checking the
   final text and the lift and spin-image issues above. To identify
   AC under another name requires an explicit representation comparison,
   including the integral lattice and the choice of reflection signs.
   Neither issue is settled by further counting of search hits.
