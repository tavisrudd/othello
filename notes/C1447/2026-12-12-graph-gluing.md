# C1447 · Recognizing the symplectic gluings

**Lane**: `gem-mining` · 12 December 2026 · New argument for independent review

**Outcome.** All the ring graphs in [BG] v1 admit the affine-design construction in [K] v2. This answers the last question of [K, §7] in those versions. Within that construction on classical affine fibres over the symplectic design, one graph test forces the embedded pair-function presentation in rank at least three. The test allows arbitrary labellings of the parallel classes and arbitrary bijections of their blocks.

External full texts read end to end for this comparison **0**. [K] is V. V. Kabanov, [Construction of divisible design graphs using affine designs](https://arxiv.org/abs/2502.12503), **partial**, v2, §§3–5, 7 and reference [1], in particular the hypotheses, constructions, ring comparison and final question. Cache `arXiv:2502.12503`, SHA-256 `4c666341dafbd40b67e748f831307cb08d0a06b3c43fe438221fa48274bbdbc3`. [BG] has the same **partial** primary read, version, locators and hash as §6 of `2026-12-12-c1447-graph-reconstruction.md` (called G below). This is a mathematical implication about those texts, not a first-solution claim. For search coverage see `2026-12-12-graph-priority.md`.

## 1. The construction and the explicit dictionary

Keep G's notation $d=2n$, $k=\mathbf F_q$, $N_j=(q^j-1)/(q-1)$. Use the projective points of the symplectic vector space $V$ to index the rows and columns. The symmetric design matrix $A$ has entry one exactly for $x\perp t$, including the diagonal. Each row has $N_{d-1}$ ones, any two different rows have $N_{d-2}$ common ones. Give every fibre $F_x$ the ordinary affine geometry of dimension $d-1$. Its hyperplanes have $N_{d-1}$ parallel classes, with $q$ blocks each. Two blocks in different classes meet in $q^{d-3}$ points. These are [K]'s affine designs with parameter $r=q^{d-3}$.

In each row choose **any** bijection $\phi_x$ from $\mathbf P(x^\perp)$ to the directions of its parallel classes, viewed as projective points in the dual translation space of $F_x$. For each $x\perp t$ match the blocks of $\phi_x(t)$ bijectively to those of $\phi_t(x)$, inversely in reverse order, identically on the diagonal. Call a pair related by $D$ when its residues are orthogonal and its blocks are matched. Thus $D$ is reflexive. To form [K]'s matrix, number the directions separately in each fibre from $1$ to $N_{d-1}$. In row $x$, column $t$, enter the number of $\phi_x(t)$ when $x\perp t$ and zero otherwise. Only the support must be symmetric. The affine dimension called $d$ in [K, §5] is $2e-1$, with $e=n$, hence one less than our $d$. Construction 1 of [K] gives $Y$ by using unmatched blocks on the support of $A$. Each diagonal block is nonzero. Construction 2 fills the unsupported blocks and gives $X$, the complement of $D$.

**Explicit answer for [K, §7].** Set $F_x=V/kx$ and choose a representative for each projective point. Label $\phi_x(t)$ by the functional $a\mapsto\omega(t,a)$. Match its level $u$ to level $u-f(x,t)$ of $\phi_t(x)$. The reverse rule is its inverse and the diagonal is the identity. This is exactly G's equation. For a ring in [BG] choose a generator $r_0$ of the radical and one lift $u_x$ of each representative. All vertices over $x$ are $[u_x+r_0\widetilde a]$ for $a\in V/kx$ by G §5. For $x\perp t$ define $f(x,t)$ as the digit in the radical of the ring pairing of $u_x,u_t$ under $r_0\widetilde c\leftrightarrow c$. Extend by homogeneity. Alternation gives zero diagonal. The ring pairing of the lifted vertices has digit
\[
 f(x,t)-\omega(t,a)+\omega(x,b).
\]
Outside the support the pairing is a unit. Thus these choices supply the row labels and every bijection for **all** $n\ge2$ and every ring in [BG]. This proof needs neither a ring classification nor a graph isomorphism search.

## 2. Recovery without prescribed labels

The counts in G §1 hold for this entire gluing family. Indeed in a common test fibre two different residues use independent hyperplane directions. Within one fibre the two vertices share a level in exactly $N_{d-2}$ directions. Thus either ordinary graph recovers its partition, the residue orthogonality relation and $D$. For a residue $t$ the tests from the various fibres give every affine hyperplane as a subset of $F_t$. In particular one can check the classical affine-fibre hypothesis directly from this system of sets, including over $\mathbf F_2$.

**Theorem.** Suppose $n\ge3$. In the family of §1 the following are equivalent.

1. The graph admits a presentation as in G by an $f\in Z_{\rm emb}$.
2. For every two vertices $P,Q$ with distinct orthogonal residues,
\[
 |\{P,Q\}^{DD}|=q(q+1). \tag{*}
\]

Here $S^D$ means the vertices related to every member of $S$. In (*) include both matched and unmatched endpoints. The theorem does not assume a pair function, linear matchings, or any agreement between direction labels in different fibres. It does assume the symplectic design and ordinary affine fibres. It does not classify all graphs with the same parameters.

Here $Z_{\rm emb}$ consists of the separately homogeneous antisymmetric pair functions on orthogonal pairs, zero on dependent pairs, for which
\[
 t\longmapsto f(t,\alpha x+\beta y)-\alpha f(t,x)-\beta f(t,y)
\]
is linear on $L^\perp$ for every totally isotropic $L=\langle x,y\rangle$ and all $\alpha,\beta$. By the calculation in G §3 this gives the full double count for every lifted pair above such a basis, independently of the two heights. This proves necessity. For sufficiency we first recover the direction labels, then the matching maps.

### Step 1. Equality in the double-perpendicular bound

Let $x,y$ be distinct orthogonal residues, $L=\langle x,y\rangle$, $T=L^\perp$. In each $F_t$ for $t\in\mathbf P(T)$ the common tests of $P\in F_x,Q\in F_y$ form the intersection of two independent affine hyperplanes. Each such intersection is nonempty, and there are no other test fibres. Thus the second perpendicular has residues only in $\mathbf P(L)$.

For any such $z$, a vertex over $z$ in the second perpendicular must match the whole intersection in every $F_t$. This is impossible unless $\phi_t(z)$ lies on the projective line through $\phi_t(x),\phi_t(y)$. When possible it specifies one level in $F_z$ for each $t$. These $N_{d-2}$ distinct directions span vector rank at least $d-2$. Hence at most $q$ choices of vertex survive in $F_z$. Equality in (*) forces exactly $q$ in **each** fibre. We have proved two facts.

* Each $\phi_t$ sends every totally isotropic projective line in $\mathbf P(t^\perp)$ to a line.
* For $z\in\mathbf P(L)$ the set $\phi_z(\mathbf P(T))$ is an entire projective hyperplane. Indeed the rank must be exactly $d-2$ and the cardinality is full. Varying $L$ through $z$ gives every hyperplane of $\mathbf P(z^\perp)$ through the point $z$, by nondegeneracy on $z^\perp/kz$.

### Step 2. Transferring ranks of directions

For distinct $x,z\in\mathbf P(L)$ take a third point $y$ on the line and fix $Q\in F_y$. For each $t\in\mathbf P(T)$, choose linear coordinates for the three directions in $F_t$ labelled by $x,y,z$. The third functional is a linear combination of the first two, with **both** coefficients nonzero. Thus when the matched $y$-level is fixed, changing the matched $x$-level permutes the $z$-levels bijectively. This remains true after composing with the arbitrary block bijections at the two ends.

Choose an origin in each fibre. Consider the list of values of a vertex in $F_x$ at its directions indexed by $t\in\mathbf P(T)$, and likewise in $F_z$. By (*) the coordinatewise bijections just described carry the first set of lists into the second. Both have cardinality $q^{d-2}$ by Step 1, so the inclusion is equality. The same cardinalities therefore agree on projection onto **any** subset of coordinates. The cardinality on a subset is $q$ to the rank of that set of linear functionals. Thus on $\mathbf P(T)$ the labelled configurations $\phi_x,\phi_z$ have the same rank on every subset.

We will also use a sliced version. If one coordinate $y$ is held fixed, the input lists and the corresponding output lists have size $q^{d-3}$ each. On either side their projection onto a coordinate set $S$ has size $q^{\operatorname{rank}(S\cup\{y\})-1}$. Indeed the list before slicing is linear, and the nonzero evaluation at $y$ takes every value equally often, also after projection onto $S\cup\{y\}$. Thus if we know only the correspondence on a slice, we can still transfer ranks after adjoining $y$.

### Step 3. Nonisotropic lines and field coordinates

Fix $x$ and a nonisotropic two-space $M\subset x^\perp$. Choose $z\in x^\perp\cap M^\perp$ independent of $x$, possible since $d\ge6$. Then $L=\langle x,z\rangle$ is totally isotropic, $M\subset T$ and $M\cap L=0$ by nondegeneracy on $M$.

Step 1 implies $\phi_x$ sends every projective subspace through $x$ to a subspace of the same dimension. Intersect hyperplanes through $x$, use bijectivity to preserve intersections and cardinality to read dimension. Thus $\phi_x(\mathbf P(M+kx))$ is a plane excluding $\phi_x(z)$. By the same reasoning $\phi_z(\mathbf P(M+kz))$ is a plane. Step 2 transfers its rank three to the image under $\phi_x$, which is also a plane by counting. The second plane contains $\phi_x(z)$. The two distinct planes contain all $q+1$ images of $\mathbf P(M)$ in their intersection, which must therefore be a line.

Now $\phi_x$ sends **all** lines to lines. The fundamental theorem of projective geometry makes it semilinear. Change coordinates independently on each affine fibre to obtain $F_x=V/kx$ with directions $a\mapsto\omega(t,a)$. Explicitly, if $t\mapsto U_x(t)$ represents $\phi_x$ with field automorphism $\tau_x$, identify a translation vector $a$ with the functional $t\mapsto\tau_x^{-1}(U_x(t)(a))$ on $x^\perp$. This changes only the labelling of levels. Denote the still arbitrary level bijections by $\rho_{xt}$. Then $D$ is given on its support by
\[
 \omega(x,c)=\rho_{xt}(\omega(t,a))\quad ((x,a),(t,c)).
\]

### Step 4. Why the bijections must be affine

Use the representatives $z=\alpha x+\beta y$ of Step 2 with $\alpha\beta\ne0$. In the display, $t$ runs through the chosen representatives of the projective points of $T$. For $Q=(y,b)$ fixed, (*) says that for each $a$ there is $e$ such that
\[
 \rho_{zt}(\omega(t,e))
  =\alpha\rho_{xt}(\omega(t,a))+\beta\rho_{yt}(\omega(t,b)),
  \qquad t\in\mathbf P(T).
\]
Each list $(\omega(t,a))_t$ is evaluation of a linear functional on $T$, and all functionals occur. The same holds for $e$. Thus the coordinatewise permutations from the equation give a bijection $T^*\to T^*$ preserving every hyperplane direction individually. As in G §2 it is scalar plus translation. Write its scalar as $\lambda$. At $t=z$ the left-hand bijection is the identity, so $\rho_{xz}$ is affine with slope $r_{xz}=\lambda/\alpha$. All distinct orthogonal $x,z$ occur this way.

Comparing slopes in the same equation now yields
\[
 r_{xt}=r_{xz}r_{zt}\qquad(t\perp x,z).
\]
Include $r_{xx}=1$ and $r_{tx}=r_{xt}^{-1}$. Thus the product around each orthogonality triangle is one. Every closed walk has product one. Indeed the residue graph has diameter two. Joining its vertices to a fixed base by paths of length at most two decomposes the product into products around walks of length at most five. Each such walk has a common perpendicular point because $d\ge6$. Coning to it proves the claim by the triangle identity, even if the point is on the walk.

Let $s_x$ be the product along any path from $x$ to the base. Then $r_{xt}=s_x/s_t$. Rescaling heights at $x$ by $s_x$ makes all slopes one. The shifts are now antisymmetric and zero on the diagonal. Write them as $-f(x,t)$ and extend from the chosen representatives by separate homogeneity. This is precisely the presentation of G §1. Apply G §3 to get $f\in Z_{\rm emb}$. ∎

**Consequence for $n\ge3$.** For each of the two ordinary graphs, within these gluings satisfying (*), there are exactly two types in odd characteristic. In characteristic two there are zero, the pure exceptional direction, and one type for each Frobenius orbit of slopes in $k$. This uses G §4 and its embedded classification input. The argument through Step 4 is independent of that input.

## 3. The smaller test and its binary boundary

**Sharpening for $n\ge3$.** For $q>2$, testing (*) only when $P\,D\,Q$ suffices. For $q=2$ it fails in general.

For the positive assertion, Step 1 still applies since each orthogonal block has matched endpoints. In Step 2 keep $Q\in F_y$ fixed and let $P$ range over the matched hyperplane in $F_x$. The $y$-coordinate of the list is fixed, so it is fixed on the image side as well. The sliced argument in Step 2 therefore transfers ranks after adjoining $y$ to every set.

In Step 3 choose three different points $u,v,w$ of $\mathbf P(M)$. In the image plane under $\phi_x$ let $w'$ on the line $wx$ map to the intersection of the image of that line with the secant joining $\phi_x(u),\phi_x(v)$. This secant misses $\phi_x(x)$ because $ux$ is totally isotropic and $v$ is outside it. For **each** $y$ on $\mathbf P(L)$ other than $x,z$, rank transfer after adjoining $y$ gives
\[
 \phi_z(w')\in \langle\phi_z(u),\phi_z(v),\phi_z(y)\rangle.
\]
Here all labels are in $\mathbf P(T)$. The line $\phi_z(\mathbf P(L))$ meets the image plane of $M+kz$ only at $\phi_z(z)$, which is off the secant of $\phi_z(u),\phi_z(v)$ by the same argument. Thus the line and secant are disjoint. Two different choices of $y$ give distinct planes through the secant. Their intersection forces $\phi_z(w')$ onto that secant. It follows that $w'$ lies in $\mathbf P(M+kz)$, whose intersection with $wx$ is $w$. This proves the required collinearity.

Step 4 now acts on affine hyperplanes of $T^*$ with prescribed value at $y$. Translate each to the same vector space $(T/ky)^*$. Every hyperplane direction is still preserved since the remaining coordinates run through all nonzero directions of $T/ky$. Each $t\ne y$ is a nonconstant evaluation. The same comparison at $t=z$ makes $\rho_{xz}$ affine and gives the slope identity except at $y$. Choosing a different third point covers the missing coordinate.

**Binary example for $n\ge3$.** Over $\mathbf F_2$ take as $F_x$ the vector space of functions on $x^\perp$ with
\[
 h(u+v)=h(u)+h(v)+h(x)\omega(u,v).
\]
Fix a quadratic refinement $Q$ of $\omega$. Every such function is uniquely $\ell+cQ$ restricted to $x^\perp$, with $\ell$ linear there and $\ell(x)=c(1+Q(x))$. Uniqueness uses the nonzero polar form on $x^\perp/kx$. This gives dimension $d-1$. The nonzero vectors $t\in x^\perp$ label all nonzero functionals by evaluation. Indeed linear members separate distinct cosets of $kx$ and a member with $h(x)=1$ separates $t$ from $t+x$ and detects $x$.

Match equal evaluations, so $(x,h_x)\,D\,(y,h_y)$ when $x\perp y$ and $h_x(y)=h_y(x)$. For distinct orthogonal $x,y$ put $z=x+y$. Over a common test residue $0\ne t\in T$ the two endpoint evaluation conditions force the value at $z$ to be the sum of the two values, because $x\perp y$. Thus the double test over $z$ requires
\[
 h_z|_T=(h_x+h_y)|_T.
\]
The prescribed function has polar coefficient $c=h_x(x)+h_y(y)$ on $T$ and value $c+h_x(y)+h_y(x)$ at $z$. Since $T/L$ has positive symplectic dimension for $n\ge3$, the coefficient is determined. It must equal the value at $z$. Conversely if equality holds, subtract $cQ$ and extend the resulting linear functional from $T$ to $z^\perp$, giving exactly two choices since the codimension is one. The same extension count at each endpoint gives two choices regardless of matching. Hence the double count is six on matched pairs and four on unmatched ones over the very same residues. By G §3 this graph has **no** pair-function presentation, even outside $Z_{\rm emb}$, since there the count is independent of heights.

## Mystery ledger · ej + tt

* **Settled.** An explicit sign and direction choice works in [K] for every [BG] ring. The recovered parallel classes can enforce field coordinates even if their initial assignments are scrambled. The all-pairs test is exact for the classical affine fibres over the symplectic design.
* **Settled.** The place where the smaller test spends $q>2$ is the choice of two different third points on a line. The binary example is an actual obstruction. This does not affect G's smaller test once the pair-function presentation is given.
* **Open.** Arbitrary nonclassical affine designs, different residue designs and a classification of the binary matched-only gluings are outside this conclusion. Rank two suffices for the construction dictionary, while recognition here uses $n\ge3$.
* **Review.** An independent targeted check supported the four-step proof and supplied the smaller-test argument and binary example, expanded here. The previous referee reviewed G, not this extension. The subsequent blind referee report in `2026-12-12-graph-gluing-referee-astra.md` recommended minor revision. The rank restrictions, local criterion, row labels, evaluation conventions and sliced argument are explicit in this revision. The counts in G are independent.
