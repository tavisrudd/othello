# Referee report: The Balancing Lemma in Natural Generality

Date: 2026-12-03. Reviewed source: `notes/C1324/report--balancing-general.org`, 70,631 bytes, SHA-256 `b94b5e9f9b65f789a7f8b4201381fe2b9092c166ca1b05543a8077b46566b5f7`. I read the complete report and both verification programs, and regenerated their checks. This review does not edit the manuscript or approve publication.

## Summary and recommendation

**Major revision, with a favorable assessment of the central mathematics.** Theorem A and Theorem B are correct under their stated substantive hypotheses. Lemma C is correct, including its strongest assertion that every minimizing tuple works for every balancing weight. The negative-cycle proof survives a step-by-step check. Corollary D has the intended valid result, but its canonical fundamental class is written in the wrong Galois module: a Tate twist is missing. The claimed “normal fan” is also incorrect as stated. The higher-dimensional algebraicity discussion overstates what its projector condition proves, and the computational description does not establish the advertised nonsplitting of its surface example.

The geometric formulation is useful: it removes irrelevant non-CM, elliptic, marking, and equal-dimension restrictions while retaining exact integral primitivity and a positive rational scalar. It is suitable as a broadly stated lemma in the larger geometric paper. It should not be presented as a new general combinatorial balancing theorem: the local existence and integral weights are consequences of classical discrete convex duality. The intrinsic geometric formulation and its application may still be worthwhile, but this review does not establish their priority.

Literature depth: **one source read in full**, two at explicitly identified partial depth, and one original-paper landing page read at abstract/metadata depth. The novelty comparison below uses an accessible primary theorem, not the abstract-only source. This is a bounded comparison, not an exhaustive priority search.

## Correctness and exact scope

### Theorem A and its geometric bridge

The following steps are correct.

1. A complex subtorus means a connected closed complex Lie subgroup containing zero. Its homology lattice is saturated because the quotient is again a torus. Translates have the same homology class but are not needed in the statement. Compact complex tori are Kähler; no projectivity or polarization is needed for the homology argument or its Hodge-type conclusion.
2. With an ordering of the factors and the complex orientation, the Pontryagin exterior-algebra description identifies the fundamental class with the primitive top exterior vector of its lattice. Nonvanishing forces every `d_i` to be at most `2g_i`; this need not be separately assumed. The zero-dimensional case has content one and is harmless.
3. The restriction of an integral diagonal isogeny to `Y` is an isogeny onto its image. Saturation of the image lattice makes restriction on integral `H^1` surjective. Consequently its pullback lattice is exactly `sum n_i N_i`, and the **positive** degree is the full finite index `[H^1(Y,Z):sum n_i N_i]`. The index is not a product of the individual block indices.
4. Pushforward gives the essential normalized formula

   \[
   [\mu_n(Y)]_d=\frac{\prod_i n_i^{d_i}}{\deg(\mu_n|_Y)}[Y]_d.
   \]
   This is an equality of integral classes although its displayed scalar is rational. The denominator is indispensable.
5. Multilinearity and the unimodular exterior pairing identify block content at a prime with the least determinant valuation of a tuple satisfying the capacities. A unit evaluation can be achieved on a decomposable tensor because these generate the dual free module. The local primitivity criterion is therefore correct.
6. There are only finitely many bad primes, namely those dividing the positive content `C`. Normalize each local weight by its minimum and multiply the prime powers. This yields positive integers with gcd one. Outside those primes each weight is a unit, the full dual lattice remains generated, and no new content appears. A positive rational scalar taking a vector of content `C` to a primitive vector is necessarily `1/C`.
7. Negating one odd-degree factor leaves the index unchanged and changes exactly the projected sign. It does not reverse the complex orientation of the image: the holomorphic map still has positive degree. For all-even degrees this construction cannot change sign, and the report's full-factor example correctly prevents a universal assertion about negative effective representatives.
8. Product Poincaré duality changes the multidegree to `(2g_i-d_i)_i`, with a fixed Koszul sign. It is integral and preserves primitivity. The rational Hodge subspace intersects the integral block in a saturated lattice; hence the Hodge-lattice conclusion follows.
9. A product and its subvariety defined over `K ⊂ C` give images defined over `K`, since the multiplication maps are defined over `K`. This requires the displayed product structure over `K`, not only an isomorphism after base change or an isogeny to a product.

The quasi-isogeny/image lemma is also correct. Clearing denominators gives integral nonzero weights; positivity follows only when the original weights were positive. Thus the audit's §2.1(2) sentence suggesting arbitrary signed rational weights can be replaced by positive ones is too broad. The theorem uses positive weights and is unaffected.

A crucial scope boundary should be visible near Theorem A: the ambient variety is an **actual product with specified factors**. On an abelian variety merely isogenous to a product there is generally no integral Künneth direct sum for that isogeny decomposition, nor independent integral scalar endomorphisms of the given variety. Transporting the argument through an isogeny introduces lattice indices. This is separate from allowing an individual factor `A_i` to be nonsplit or simple, which the theorem does allow.

### Theorem B

The dual restriction, saturation, and index argument carries over exactly. The orientation transported along `D_n` makes the index scalar positive even without complex geometry. Finite ranks, a finite number of blocks, nonzero selected component, and integral content are essential to this proof. Explicitly say `r ≥ 1`; otherwise the gcd normalization is undefined for an empty tuple. Rank zero is valid.

Saturation is a convenient normalization, not a sharp necessary hypothesis for the existence conclusion: for an arbitrary finite-rank sublattice first replace `L` by its saturation. Its top vector changes by the positive finite index, which divides every block content. Apply the saturated theorem and recover the same displayed `1/C` conclusion for the original vector. This optional observation should not be confused with the surjectivity used inside the stated proof.

### Lemma C, checked step by step

The modules need not be full lattices individually; they must be finitely generated over the valuation ring, and a tuple of the prescribed capacities must span `V`. Repeated underlying generator vectors should be regarded as differently labelled occurrences until linear independence rules out duplicates. No assumption of rationality over `Q`, a polarization, or even rank is used.

* The sum of the modules is a full lattice, bounding determinant valuations below. Discreteness gives a minimum; expansion in finite generating sets proves that some generating-set tuple realizes it.
* Each finite edge cost is attained on a generator and a basis coordinate. If a capacity is zero its vertex has no incoming edge, so it cannot appear in the chosen negative cycle. Zero coefficients correctly correspond to absent edges.
* The containment of weighted generators in the weighted chosen basis is exactly `w_i-w_j ≤ c(j→i)`, with the direction and sign as printed. The reverse containment is automatic.
* A negative closed walk contains a negative simple cycle. There are finitely many simple cycles, so choosing one of minimum mean and then minimum length is legitimate.
* One basis vector is selected per visited block; simplicity makes them distinct. Replacing each selected vector by a generator from the same block preserves every capacity. The transition determinant is the displayed principal block determinant, with no hidden sign in the full transition identity.
* Every nonzero permutation term has valuation at least `s μ`. Equality forces every cycle in that permutation to have minimum mean. Minimal length forces a single cycle on the same vertex set.
* If that cycle differs from the chosen cycle, the shortcut cycle and complementary closed walk partition the **multiset** union of edges. Their lengths sum to `2s` and their costs to `2s μ`. Minimum-mean lower bounds force the shortcut to have mean `μ`, contradicting minimal length. The loop case is separate and valid. Thus there is a unique least-valuation determinant term and no cancellation, even at `p=2`.
* The resulting nonzero determinant makes the replacement a valid independent tuple and lowers its valuation, contradicting minimality.
* Shortest-path distances now supply integer solutions. They are potentials: the advertised proof is potentials-free only in the determinant uniqueness argument, not in the entire balancing construction.
* For part (3), equality of determinant valuations inside a lattice is equivalent to index one. All tuples with the same capacities receive the same valuation shift, so any one generating tuple is minimizing, and every minimizing tuple then generates. This proves basis-independence of the balancing set.

The assertion about ramification needs rephrasing. A ramified discrete valuation is still discrete. What fails is insisting on powers of `p` and integer exponents when the valuation is normalized by `v(p)=1` and the value group is finer than `Z`. Over any discretely valued field, normalization by a uniformizer restores the same integer-weight proof. Finite generation cannot simply be omitted: an unbounded module such as `Q_p e` has no determinant minimum and cannot be made a lattice by scalar multiplication.

### Corollary D

The canonical degree-`2k` cycle class belongs to

\[
\left(\bigwedge^{2k}T_\ell A\right)(-k),
\qquad
[Y]_{\ell,d}\in
\left(\bigotimes_i\bigwedge^{d_i}T_\ell A_i\right)(-k).
\]

Indeed `H_1` is the Tate module, while the canonical top fundamental class is a map `Z_l(k) → wedge^{2k} T_l Y`, or a vector after twisting by `(-k)`. Writing it as an untwisted vector requires a compatible noncanonical trivialization of `Z_l(1)`. Without this, an untwisted “fundamental class” is not canonically defined and generally is not Galois invariant. Replace the statement and pushforward proof consistently by the twisted version. The elementary lattice argument and primitivity survive unchanged.

No ordering of `Q_l` is intended by `Q_{>0}[Y]`: explicitly mean the image of a positive **rational** number acting on the class, namely `prod n_i^{d_i}/deg(f)`. The degree formula makes the same rational scalar work at every allowed prime.

For arbitrary, even imperfect, `K`, the quotient by an abelian subvariety exists and the geometric Tate sequence is exact for `l ≠ char K`; its free quotient makes the inclusion saturated. All chosen integers are prime to the characteristic, so the ambient isogeny and its restriction are finite étale. Here degree equals geometric kernel order. At an individual prime the Tate-module index is the `l`-primary part of the degree, not generally the whole degree. The report correctly uses equality of valuations at this point. These facts also explain why neither an infinite set `Σ` nor the characteristic prime is covered. Empty `Σ` is harmless.

Primitivity is defined in the full geometric integral block. For the correctly twisted, Galois-fixed class this is equivalent to primitivity in the invariant submodule, because invariants of a torsion-free module are saturated. It is not a statement that the image of algebraic cycles is saturated.

### Tropical and algebraicity remarks

The real polyhedron formula is correct, but one extra sentence should justify passage from integer weights to real weights: coefficient inequalities imply all determinant inequalities termwise; conversely, a single-generator replacement minor detects each coefficient inequality. The fixed-degree determinant shift then gives the stated equality over `R`.

**The fan claim is false.** In the report's own two-isogeny example, modulo common translation the three regions are `(-∞,0]`, `[0,1]`, and `[1,∞)`. In particular `[0,1]` is not a cone. Use “the polyhedral complex dual to the lower regular subdivision,” with repeated cells identified and faces included, or a slice of the normal fan of the lifted polytope. Do not call these regions a normal fan in the original weight space. The simultaneous-balancing intersection criterion remains correct. Also, `mu_{p^w}` is not an integral isogeny for negative entries of `w`; there `f(w)` is a local determinant/covolume function, not literally the valuation of an isogeny degree.

An integral algebraic projector is a **sufficient** condition for obtaining an algebraic cycle representing the projected class. The report does not prove that such a projector is necessary for this particular class, nor does failure to supply a projector establish a counterexample to algebraicity. Replace “requires” by “this argument additionally uses,” and “Settled (No without extra hypothesis)” by a precise statement that the present proof alone gives no unconditional algebraicity extension. The elliptic projector and extreme-degree projectors are explicit. Supply a proof or exact reference for the principally polarized surface assertion, distinguishing an integral cycle inducing a cohomological projector from a Chow-idempotent decomposition. This review does not refute that surface assertion; it flags an unsupported additional claim.

## Computational evidence and independent examples

All five supplied checksum entries passed. Python `--check` reproduced the recorded JSON and GP witness file exactly. PARI/GP replay passed all **9 featured cases, 69 multidegrees, and 39 sign flips**. The Python sweep records **60 configurations and 452 multidegrees**, including 444 with content greater than one; its two negative-cycle tests check all 6 and 24 permutation terms respectively. These finite calculations support the formulas, not universal validity.

Commands, run from `/home/tavis/src/othello`:

```sh
python3 notes/C1324/balancing-general/verify_balancing.py --check
(cd notes/C1324/balancing-general && sha256sum -c SHA256SUMS)
nix shell nixpkgs#pari -c gp -q notes/C1324/balancing-general/replay_check.gp
```

The pinned supplied manifest contains:

| File | Bytes | SHA-256 |
|---|---:|---|
| `verify_balancing.py` | 51677 | `502827b002881dd1ef9b19accc7e8ae5db7f8cb950e4a5c8e5878829834b4600` |
| `results.json` | 84584 | `97dd4a41f0f4376ed3067e22eb72c13b290607704bf95e902319b2534f7547ec` |
| `featured_witnesses.gp` | 6261 | `fe3d2d0bb96842c51e92a3bea6bdef77a08fcc3929aa03838f104ce121f267cd` |
| `replay_check.gp` | 4578 | `41daf48a75d8861dbd6ca10f6400d804d2ecf2092739929b372871d7a82e3462` |
| `replay_check.out` | 754 | `c3bd3a2f0fda14bb5911f75ef5db44b18f1d53df641aa221b70925d973162664` |

The certification boundary needs two qualifications. The independent GP verifier checks lattice arithmetic and transported orientation; it does not test complex structures, polarizability, simplicity, or nonsplitting. In particular `ex4` calls its surface nonsplit because its period-lattice matrix couples the two factors. Coupled coordinates alone do not prove nonsplitting: a change of rational complex coordinates may split the torus. The code supplies a valid surface isogenous to `E²`, but no idempotent obstruction establishing that it is not isomorphic to a product. The claim may be true for that input; it has not been certified. Likewise the `Q(zeta_5)` examples use the mathematical input of a common primitive CM type and a known abelian surface; invariant rational matrices alone are not a certificate of these geometric properties.

### Fresh example 1: a provably nonsplit surface with mixed CM types

Let `E=C/(Z+iZ)` and `F=C/(Z+sqrt(-2)Z)`. Their endomorphism fields differ, so they are nonisogenous. Write the ordered rational homology coordinates as `(e_1,e_2,f_1,f_2)`, with positive elliptic orientations. Set

\[
M_S=(\mathbf Ze_1+\mathbf Ze_2+\mathbf Zf_1+\mathbf Zf_2)
       +\mathbf Z(e_1+f_1)/3,
\qquad S=\mathbf C^2/M_S.
\]

Then `S=(E×F)/< (e_1+f_1)/3 >` is an abelian surface isogenous to `E×F`. It is **not isomorphic to a product of elliptic curves**, even without a polarization: the only rational elliptic subspaces are the `E` and `F` subspaces, since they are nonisogenous. Their intersection lattices with `M_S` are precisely the original two lattices, and their sum has index three in `M_S`. Any product decomposition would have to use these two subspaces and would force index one. This argument addresses actual splitting, rather than merely a coupled coordinate description.

Let `q:E×F→S` be the quotient map and take

\[
Y=\{(q(x,y),[2]x,[5]y):(x,y)\in E\times F\}
\subset S\times E\times F.
\]

The parametrization is injective: its kernel must be in the diagonal cyclic group of order three and also in `E[2]×F[5]`, hence is zero. In the basis `((e_1+f_1)/3,e_2,f_1,f_2)` of `M_S`, followed by the usual bases of `E,F`, the saturated inclusion matrix is

\[
U=\begin{pmatrix}
3&0&0&0\\0&1&0&0\\-1&0&1&0\\0&0&0&1\\
2&0&0&0\\0&2&0&0\\0&0&5&0\\0&0&0&5
\end{pmatrix}.
\]

For blocks `(4,2,2)` and `d=(2,1,1)`, the five nonzero minors, in lexicographic row-set order, are `(-30,30,10,-10,-10)`, giving **C=10**. Choose **n=(10,5,2)**. Replacing the final four rows of `U` by `I_4` gives a saturated matrix `V` and `D_n U=10V`. Hence **degree=10^4=10000**, and the new selected coordinates are `(-3,3,1,-1,-1)`. The scalar is `10²·5·2/10000=1/10`. The gcd of the weights is one and their prime support is exactly contained in `{2,5}`. The factor `S` remains the specified nonsplit surface throughout; the ambient space is still the actual product `S×E×F` required by Theorem A.

This is a genuinely mixed isogeny-type example. It does not mislabel an isogenous product as a simple surface, and it also supplies CM factors of two distinct fields. No numerical period approximation enters the computation or nonsplitting argument.

### Fresh example 2: nonrational CM multiplication and an odd-degree sign

For `E=C/Z[i]`, take `Y={( (2+2i)x,x ):x∈E} ⊂ E²`. Its matrix is

\[
U=\begin{pmatrix}2&-2\\2&2\\1&0\\0&1\end{pmatrix}.
\]

For `d=(1,1)`, the four mixed minors are `(2,2,-2,2)`, so **C=2**. With **n=(1,2)**, the saturated matrix is

\[
V=\begin{pmatrix}1&-1\\1&1\\1&0\\0&1\end{pmatrix},\qquad D_nU=2V.
\]

Thus **degree=4**, scalar `2/4=1/2`, and mixed minors `(1,1,-1,1)`. Negating the first weight changes all four to their negatives while keeping the degree four. The endomorphism is genuinely nonrational, but the balancing weights are ordinary integers. The other block contents are initially `(8,1)` in degrees `(2,0)` and `(0,2)`; they become `(2,1)`, illustrating that this balancing does not primitively normalize every degree.

The complete independent checker and its exact output are embedded below, so this single-file deliverable contains all new inputs, generator, and certificate. It uses direct permutation determinants rather than the submitted Bareiss/SNF implementation. As a second implementation, PARI/GP gave Smith invariants `[1,1,1,1]` for both mixed matrices and `[1,1]` for both CM matrices; the corresponding scaled indices were `10000` and `4`. These are also certified by the displayed factorizations. The checker verifies all maximal minors, including zeros, not merely their gcds. It does not test theorems over arbitrary inputs or replace the geometric proof of nonsplitting.

## Classical antecedents and significance

The lattice mechanism is a special case of integral valuated-matroid intersection duality. A precise accessible primary reference is Murota's **Theorem 1, printed page 1**, with its all-minimizers identity (4), in *A Proof of the M-Convex Intersection Theorem* (METR 2004–03). It supplies integral separating weights for two integer-valued M-convex functions; printed pages 4–7 construct the weights with shortest paths. [Murota's primary text](https://kzmurota.fpark.tmu.ac.jp/paper/METR04-03.pdf).

Here is my explicit specialization, rather than an assertion based on similar terminology. Choose finite labelled generating sets `G_i` for `N_i`, enlarged to include a chosen minimizing tuple. On their disjoint union put `h(X)=v(det X)` for basis-sized independent subsets and `+∞` otherwise. The determinant Plücker relations give the valuated basis-exchange inequality, so `h` is M-convex. Let `b` be the zero/`+∞` indicator of subsets selecting exactly `d_i` elements in each block; this is the base indicator of a partition matroid. A minimizing tuple `B` minimizes `h+b`.

The duality theorem gives integer element prices `p` with `B` minimizing both `h-p` and `b+p`. The latter condition says that in each block every selected price is at most every unselected price. Choose an integer `t_i` between their maximum and minimum, with the obvious one-sided choice if the block is wholly selected or unselected. For every basis `X`,

\[
 t(X)-t(B)\le p(X)-p(B),\qquad
 h(X)-h(B)\ge p(X)-p(B),
\]

so `B` minimizes `h-t`. Put `w_i=-t_i`. The scaled chosen determinant then has minimum valuation among **all** scaled basis minors, hence generates the determinant ideal of the lattice generated by all scaled vectors. Its index is one. This proves Lemma C(2); shifting all `w_i` gives the nonnegative normalization. Equal determinant valuations give part (3). This argument also explains why capacities greater than one do not create a new theorem.

The report's compressed block graph and determinant proof provide a useful self-contained presentation. The general negative-cycle/shortest-path paradigm, integer dual weights, and invariance across optimal solutions are classical. I have not located or certified the exact minimum-mean, minimum-length determinant-uniqueness argument as a prior published lemma; absence of a located match is not a novelty claim. Theorems A/B and corrected D follow by the lattice realization and local-to-global assembly, so a novelty assertion must identify a geometric formulation or application beyond this classical local theorem.

### Source ledger and coverage

| Source | Read depth, access, version, and precise use |
|---|---|
| Murota, *A Proof of the M-Convex Intersection Theorem*, METR 2004–03 | **full text**: all printed pages 1–8, including definitions and proof; author PDF opened in browser and complete cached text read. Theorem 1, p. 1, supplies the classical theorem used above. Cache `author:Murota-METR04-03`, 169194 bytes, SHA-256 `5c604d4a3bb848237c4e5cac14438afa86c6017efd7dd946f2894782c1089e8c`. |
| Murota, *Discrete Convex Analysis*, HIM Summer School 2015 | **partial**: §2.2.3 (exchange definitions, pp. 4–5) and §4.2's matroid/valuated-matroid discussion, p. 12. Author PDF opened and these passages read in cached text; confirms terminology and the valuation/M-concavity sign convention. It is the author's revised extract from a 2009 chapter, not a reading of that complete chapter. Cache `author:Murota-DCA-2015`, 251983 bytes, SHA-256 `f01bf17ae8c46aeaa2f635631cfe70cb37176aedbda52249cc03c8716ca1a7db`. [Text](https://kzmurota.fpark.tmu.ac.jp/paper/HIMSummerSchool15Murota.pdf). |
| Milne, *Abelian Varieties*, v2.00, March 2008 | **partial**: Theorem 2.3 and proof, p. 13; §12 opening, Theorem 12.1 and exterior-algebra proof framework, pp. 54–56. Official PDF opened; corresponding cached passages read. These supply the classical Betti and integral étale exterior-algebra identifications, not balancing. Cache `author:Milne-AV-2008`, 1291594 bytes, SHA-256 `f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef`. [Text](https://www.jmilne.org/math/CourseNotes/AV.pdf). |
| Murota, *Valuated Matroid Intersection I: Optimality Criteria*, SIAM J. Discrete Math. 9 (1996), 545–561, DOI `10.1137/S0895480195279994` | **abstract/metadata only**: publisher landing page and author's bibliography opened. Full article access was gated; I did not read its Theorem 4.2 and do not attribute an exact statement to it from secondary search snippets. Its abstract identifies potential and negative-cycle optimality criteria. The accessible 2004 primary theorem, not this inaccessible earlier article, supports the exact comparison. [Publisher](https://epubs.siam.org/doi/10.1137/S0895480195279994). |

Bounded web searches used the literal queries `Murota valuated matroid intersection weight splitting theorem integral`, `principal minors integral diagonal conjugation valuation matrix theorem`, `"Murota" "Valuated matroid intersection" "pdf"`, `"M-convex" "aggregation" "subgradient" Murota`, `abelian varieties integral Kunneth projectors principally polarized surfaces integral Chow Kunneth decomposition`, and `"valuated matroids" "determinants" Dress Wenzel pdf`. Search snippets served only to find accessible primary texts. No result set or citation graph was exhaustively screened; no forward-citation negative is asserted. MathSciNet, zbMATH, Google Scholar, and the three citation-count services are **not covered**. The unavailable 1996 full text and an exact primary reference for the surface-projector parenthesis remain access/attribution gaps, not negative findings. This is enough to establish a classical implication, not enough to establish priority of the geometric wording.

Novelty propagation: this report is a referee recommendation, not a changed claim-ledger verdict. The manuscript, claim ledger, lane snapshot, and public summary were not edited or represented as synchronized. Before adopting a novelty change, the author must identify and update the owning ledger row and every surface repeating it; this review has not performed that cross-surface inventory.

## Exposition, major revisions, and editorial verdict

The proof is unusually explicit about determinant cancellation, index normalization, and prime support, and those details are valuable. The main result is obscured by a long audit of a previous sketch and repeated executive-summary/mystery-ledger assertions. A journal treatment should state the lattice theorem first, prove the local lemma, then give geometric realizations. Keep the repair history and machine-test inventory in supporting notes. The claimed line savings for Paper A are editorial estimates, not mathematical evidence; I have not audited a proposed shortened manuscript.

The required revisions are:

1. Correct the Tate-twisted formulation and Galois meaning of Corollary D.
2. Replace the normal-fan assertion and distinguish negative-weight local covolumes from isogeny degrees.
3. Attribute the classical integral duality theorem and explain its precise relation to Lemma C; do not infer novelty from the absence of citations in the draft.
4. Supply a genuine nonsplitting argument for `ex4` or weaken its label; the fresh example above can replace it. State clearly that the ambient product assumption is not an isogeny-product assumption.
5. Recast the integral-algebraicity limitation as a limitation of the proof, and support the surface-projector parenthesis precisely.

Minor revisions: specify `r≥1` in B; use “primitive vector on the positive ray” rather than “generator of a ray intersection”; normalize ramified valuations correctly; restrict the arbitrary-quasi-isogeny positivity sentence; qualify “potentials-free”; and distinguish computational arithmetic certification from supplied geometric structure. No correction to the central negative-cycle argument is required.

**Editorial decision:** invite a major revision as a lemma and application within the geometric paper. As a standalone research paper centered on a new local balancing principle, the present originality case is inadequate: the main local existence statement is already implied by classical duality. The geometric formulation is mathematically useful, and the identified defects are repairable without weakening Theorems A or B.

## Closeout: extra-value and expert-perspective pass

The independent specialization to classical duality resolves the most consequential positioning question. The glued surface resolves the evidentiary gap between “coupled coordinates” and actual nonsplitting. No unexplained numerical behavior remains in the new examples: the degree identities follow directly from `D_nU=10V` and `D_nU=2V`. The remaining questions are bounded editorial gates: exact attribution of the special determinant proof, verification or replacement of the original `ex4` nonsplitting claim, and a precise source/construction for the surface-projector assertion. They are not counterexamples to balancing and should not be marked settled by the current computations.

## Embedded exact checker and certificate

Extract the following single `python` block, retaining its final newline, to `review-check.py` in scratch and run `python3 review-check.py`. Its byte count is 2025 and SHA-256 is `1dda8552872982d9618285ff9696b2bd5464437c9294a7a4797ab23dacb5b001`. Executed with Python 3.14.8 and independently checked with PARI/GP 2.17.3. Python standard-library integer arithmetic suffices; there is no randomness or external package. The exact output block is 259 bytes and SHA-256 `c16d165fe114ffafdfb6fabeb196975d805d3eb4411ee8e627f0c2b729709158`.

```python
from itertools import combinations, permutations
from math import gcd, prod

def det(a):
    m = len(a)
    return sum((-1)**sum(q[i] > q[j] for i in range(m)
                         for j in range(i + 1, m))
               * prod(a[i][q[i]] for i in range(m))
               for q in permutations(range(m)))

def check(name, u, v, blocks, d, n, content, degree):
    labels = [i for i, b in enumerate(blocks) for _ in range(b)]
    m = len(u[0])
    old_gcd = new_gcd = scaled_gcd = block_gcd = 0
    old_coordinates = []
    new_coordinates = []
    for j in combinations(range(len(u)), m):
        a, b = det([u[t] for t in j]), det([v[t] for t in j])
        factor = prod(n[labels[t]] for t in j)
        assert a * factor == degree * b
        old_gcd = gcd(old_gcd, a)
        new_gcd = gcd(new_gcd, b)
        scaled_gcd = gcd(scaled_gcd, a * factor)
        weight = tuple(sum(labels[t] == i for t in j)
                       for i in range(len(blocks)))
        if weight == d:
            block_gcd = gcd(block_gcd, a)
            assert a == content * b
            if a:
                old_coordinates.append(a)
                new_coordinates.append(b)
    assert (old_gcd, new_gcd, scaled_gcd, block_gcd) == (1, 1, degree, content)
    assert prod(n[i]**d[i] for i in range(len(n))) * content == degree
    print(name, 'C=', content, 'degree=', degree, 'n=', n)
    print('nonzero coordinates:', old_coordinates, '->', new_coordinates)

u = [[3,0,0,0], [0,1,0,0], [-1,0,1,0], [0,0,0,1],
     [2,0,0,0], [0,2,0,0], [0,0,5,0], [0,0,0,5]]
v = u[:4] + [[1,0,0,0], [0,1,0,0], [0,0,1,0], [0,0,0,1]]
check('mixed', u, v, [4,2,2], (2,1,1), (10,5,2), 10, 10000)
u = [[2,-2], [2,2], [1,0], [0,1]]
v = [[1,-1], [1,1], [1,0], [0,1]]
check('Gaussian', u, v, [2,2], (1,1), (1,2), 2, 4)
# Negating the first block multiplies every degree-(1,1) minor by -1.
assert [det([[-x for x in v[i]], v[j]]) for i in range(2) for j in (2,3)] == [-1,-1,1,-1]
print('PASS: all maximal minors, saturation, degree, block content, sign')
```

Expected output:

```text
mixed C= 10 degree= 10000 n= (10, 5, 2)
nonzero coordinates: [-30, 30, 10, -10, -10] -> [-3, 3, 1, -1, -1]
Gaussian C= 2 degree= 4 n= (1, 2)
nonzero coordinates: [2, 2, -2, 2] -> [1, 1, -1, 1]
PASS: all maximal minors, saturation, degree, block content, sign
```
