# C1456 · A semistable limit at infinity and the fixed-mass Hodge profile

12 December 2026 · Private. Use C1455 `sunset/sunset-order.tex` at 63e1d1a7a, the infinity calculation in C1455 `2026-12-12-radial-zero-infinity.md` §§1–2 and the rational summand of `2026-12-12-sunset-group.md` §§2–3. The latter calculation of the group itself is unnecessary. The external inputs and precise source scope for the limits are in C1455 `2026-12-12-limits-sources.md`. The distinction between several variables and one variable is recorded in C1455 `2026-12-12-hodge-reading.md`. No priority claim.

## 1. Statement

Fix $n\ge3$ positive masses, $h=n-2$, with $l$ distinct mass values of multiplicities $n_1,\ldots,n_l$. Use
\[
 B(z)=\prod_j(1+z+\cdots+z^{n_j}),\qquad B_j=[z^j]B,\qquad B_{-1}=0 .
\]
Let $T_\mathbb Q$ be the simple rational summand from the single-threshold construction of the group note, the subsystem of $H^h(X_s,\mathbb Q)$ carrying the holomorphic residue. Here the fibre is the smooth projective resolution of the two-dimensional sunset hypersurface of C1455, and $s$ varies with the masses held fixed.

**Theorem.** At $s=\infty$ the pencil has a projective semistable model without any base change. All closed intersections of its central components have Tate cohomology. In particular the nearby limit on the full middle cohomology is Hodge–Tate. On the smooth fibres the distinguished summand has
\[
               h^{j,h-j}(T)=B_{\min(j,h-j)},\qquad 0\le j\le h .
\]
The formula concerns the moving summand that carries the residue, with no claim that it accounts for every other class. For distinct positive masses the numbers are the folded binomial coefficients $\binom{n}{\min(j,h-j)}$. The formula holds on every fixed positive ray of the indicated multiplicity pattern, including coincident signed sums.

## 2. Complete the rational map on the ambient space

Use $t=1/s$. On the smooth projective permutohedral variety of C1455 Proposition 5.1 the rational function is
\[
             t=\frac{P_0}{AB_0},\qquad P_0=\prod_{i=1}^{n-1}t_i,
\]
in each chart there. The numerator is the reduced toric boundary, with each component occurring once. The two other divisors are the hyperplanes in ordinary and reciprocal coordinates. Near the boundary these divisors together with the toric boundary form a simple normal crossing arrangement. This follows from the independence of the prefix and suffix derivatives proved in that proposition. No transversality assertion on the two divisors away from the boundary is needed.

Blow up each intersection of a boundary component with $A=0$, taking strict transforms throughout, in the order used for C1455. Then do the same for $B_0=0$. Omit empty intersections. Locally the expression is, up to a unit,
\[
                   t=\frac{z_1\cdots z_k}{ab},
\]
where either denominator coordinate may be absent. The step at $(a,z_1)$ has the two charts
\[
 z_1=av:\quad t=\frac{v z_2\cdots z_k}{b},\qquad
 a=z_1 w:\quad t=\frac{z_2\cdots z_k}{wb}.
\]
In each chart one of the two strict transforms is absent. The exceptional divisor has order zero in the ratio. The same rule works with $b$. The arrangement including exceptional divisors stays simple normal crossing near the inverse image of the original toric boundary. This restriction matters. At masses $(1,1,2)$ in the open torus the two denominator hypersurfaces are tangent at $[1:1:-1/2]$, over $s=0$. After all the $a$ steps no component of the strict numerator meets the strict divisor of $a$, as later blowups cannot make disjoint strict transforms meet. Likewise after all the $b$ steps. This resolves the rational map, including on charts with no remaining numerator factors, where $1/t$ is regular. The full torus presented no base point initially.

For finite nonzero $s$ on the smooth base, the $b$ steps leave the C1455 fibres isomorphic. Indeed wherever a remaining numerator component meets the strict divisor of $b$, $a$ is absent and the fibre equation gives $b$ equal to a unit times $\prod z_j$. On this fibre $(b,z_i)$ is the invertible ideal $(z_i)$. Indeed $z_i$ is a nonzerodivisor since the equation eliminates $b$ up to a unit in local coordinates. The blowup of this invertible ideal is the identity, also relatively. Equivalently the strict transform is the graph of $b/z_i$ there. This remains true after each step by the displayed chart rule. The $a$ steps are exactly those used to define the original resolved family. Thus on a punctured disk at infinity we have that same smooth projective family.

The resulting total space is smooth and projective. Near $t=0$ the map is a unit times a product of distinct boundary coordinates and all components are the strict transforms of the original toric boundary divisors. Restrict to a disk avoiding the other critical values. This is the asserted projective semistable model. In particular no finite-order descent ambiguity enters the monodromy.

## 3. Tate strata

We call a mixed Hodge structure Tate here if the odd weight gradeds vanish and those of weight $2j$ have only type $(j,j)$. The property is stable under extensions, subquotients, tensor products and Tate twists. We work with cohomology of compact support on open strata.

Before the last two rounds of blowups, stratify the toric boundary by torus orbits and by membership in each of the two other divisors. Every orbit in the boundary lies in a chart with certain $t_i=0$ and the rest nonzero. On this orbit let $i$ and $j$ be the first and last zero indices. The only surviving terms of $A$ use the prefix variables before $i$ and those of $B_0$ use the suffix variables after $j$. The change to successive prefix products in the first group and successive suffix products in the second is an invertible monomial change of torus coordinates. In these separate groups the two equations are affine linear, each with a nonzero constant term. Empty variable groups give an empty zero set. The intervening variables give an independent torus.

Consequently each such stratum is a product of affine hyperplane arrangement complements, possibly on a hyperplane itself, with a torus. Coordinate hyperplanes account for the nonzero requirements. These have Tate compactly supported cohomology by induction using deletion of a hyperplane, the long exact sequence and affine space as the starting case. Intersections of the hyperplanes are affine spaces or empty. This argument handles either membership condition on either factor.

For clarity about the blowups, retain the entire arrangement over the boundary, including every exceptional divisor. Each centre is the intersection of two named transverse divisor components. Over a stratum outside the centre the induced pieces are unchanged. Above a stratum in the centre the exceptional projective line bundle is the projectivization of a sum of two line bundles, from the two defining divisors. The strict transforms of the two defining divisors give the two distinguished sections. The remaining components that contain the stratum pull back over it with the entire projective line as fibre, by the other independent local coordinates. The three new pieces are two copies of the stratum and the complement of those sections, a line bundle with its zero section removed. Their compactly supported cohomology is Tate by the bundle formula and the long exact sequence. This argument applies to all preimages over the original boundary, including sections on exceptional divisors of order zero. It proves the assertion by induction, using the finite stratification by incidences and orbit preimages, or refining each stratum by its successive section choices. Each step refines a locally closed filtration by closed sections and their complement.

Every closed intersection of central components is proper and smooth and is a union of these strata. More explicitly, pull back a closed filtration by orbit closures and divisor incidences, then at each blowup insert the section filtration over each earlier stratum. Given consecutive closed steps $E\subset F$, one inserts over a stratum in the centre the inverse image of $E$ together with the two sections over $F\setminus E$. This union is closed in the inverse image of $F$ since the sections are closed over the stratum. Each final piece is wholly inside or outside a given named intersection, so restriction gives a filtration of that intersection. The long exact sequences prove that its cohomology is Tate.

## 4. The distinguished summand

Steenbrink's weight spectral sequence for a projective semistable degeneration now has only Tate terms on the first page in every total degree. The terms are direct sums of twists of the cohomology groups in §3. The graded pieces of the limit are therefore Tate. We use comparison with Schmid on the graded pieces and the identification of the monodromy weight filtration centred at $h$, as detailed in the source note. The filtration on the smooth variation has the same ranks in the limiting flag.

By the single-line argument in the group note, the middle pairing on $T_\mathbb Q$ is nondegenerate, and its orthogonal projector is a rational flat map of Hodge type $(0,0)$. It commutes with the logarithm of local monodromy. It respects the weight filtration by uniqueness and the limiting Hodge filtration by passing to the limit of invariant flags. Its image in the limit is Hodge–Tate with monodromy filtration centred at $h$ by the projector-compatible direct sum. The ranks of the induced Hodge filtration on the summand are unchanged, since the trace of a projector restricted to a stable subspace of a converging flag is continuous and integral. Consequently
\[
              h^{j,h-j}(T)=\dim\operatorname{Gr}^{W}_{2j} T_{\lim}.
\]
There is no Tate twist in this equality. We have taken the residue in the hypersurface cohomology, of weight $h$.

C1455 gives infinity blocks of sizes $h+1-2k$ with multiplicities $B_k-B_{k-1}$ for $0\le k\le\lfloor h/2\rfloor$. One may use the solution representation there because dualizing does not change sizes of unipotent blocks. Each such block contributes once in weights
\[
                      2k,2k+2,\ldots,2h-2k
\]
by the defining monodromy filtration. The multiplicities at $2j$ telescope to $B_{\min(j,h-j)}$. This proves the theorem.

## 5. Consequences and checks

* For $n=4$ the profile is $(1,l,1)$ with $l$ the number of distinct masses. It gives rank six for distinct masses, rank three for one mass value. For $n=5$ it is $(1,l,l,1)$. At $n=6$ and three mass groups the profile is $(1,3,B_2,3,1)$, where $B_2$ equals three plus the number of groups that repeat. The resulting ranks $12,13,14$ distinguish the three partitions in §7 of the order note.
* On the full middle cohomology there is just one block of size $h+1$. Indeed the limit is Hodge–Tate, the smooth top Hodge dimension is one, and $\operatorname{Gr}^W_{2h}$ counts exactly those blocks. The summand $T$ accounts for it. Thus the $h$th power of the monodromy logarithm vanishes on the orthogonal complement. This assertion does not require a claim of purity for the entire nearby limit.
* The construction also makes the origin of the longest block visible. A maximal toric crossing in a permutation chart is disjoint from both hyperplanes by their nonzero constant terms. Hence all $n!$ maximal crossings persist. No new maximal crossings occur. A point on $n-1$ distinct strict numerator components must map to the intersection of the corresponding original components, where the map was already an isomorphism. Counting these points alone does not identify an integral monodromy coefficient.
