# C1445 · The surface group at seven and every power of two

12 December 2026. Private research beyond the frozen skewness-distribution v0.5.0. Use §13 in papers/skewness-distribution/seven.tex at 947788a5a, including its labels for the generators, lattice and cone. All arguments below are by hand. No search, numerical evidence or priority claim.

## 1. From thinness to compact convex core

Let $\Gamma$ denote the group with its faithful projective action on the positive rays $\mathbb H^4$. Use the representative preserving the future cone for geometry. For congruences use the original integral reflections. Write $D$ for the open chamber and take its closure in the compact projective ball. The action is discrete and proper on the interior by integrality.

**Claim.** No ideal point of $\overline D$ is a limit point of the group. Consequently $\Gamma$ acts cocompactly on the hyperbolic convex hull of its limit set.

Here is the local argument that upgrades the single strict ray of §13. At an ideal point $y$ of the closed chamber the set of zero walls has size at most two. Two must be neighbours in the twelve-cycle. Crossing a zero wall $n$ by $g_n$ carries $y$ to the closed chamber again. Indeed $g_n n=-n'$ and the two neighbours of $n$ map to the two neighbours of $n'$ with positive sign. For $u,v,w,t$ respectively the neighbour pairs map as
\[
 (w,v)\to(v,w),\quad (u,t)\to(u,P^{-1}t),\quad
 (u,P^{-1}t)\to(u,t),\quad (v,Pw)\to(Pw,v).
\]
Rotate for the remaining cases. Every non-neighbour of $n'$ pairs strictly positively with the image because it cannot pair nonpositively together with $n'$. Thus the zero set is transported exactly, reversing the sign in the crossed coordinate alone.

By continuity, near $y$ all the strictly positive inequalities stay positive along each of the finitely many paths crossing a subset of these zero walls once each, in either order. Any nearby generic timelike point therefore reduces into $D$ in at most two moves. Fix a generic $z\in D$. If $gz$ lies in that neighbourhood, a word $r$ from a fixed finite list has $rgz\in D$, so $rg\in\langle P\rangle$. Only finitely many such $g$ occur. This excludes ideal accumulation there.

The closed chamber covers the interior up to translation. In fact minimization of height still terminates at a point with all pairings nonnegative when ties occur. In the Klein ball the closed convex hull of a closed subset of the ideal sphere meets the sphere only in that subset, by strict convexity and compactness. Hence intersecting the hull of the limit set with the closed chamber gives a compact set meeting every orbit in the hull, proving the claim.

## 2. Nine genus-three kernels

Write $B_0$ as in §13. The presentation becomes
\[
 PA B_0 C J=1,\qquad P^3=A^2=B_0^2=C^2=J^2=1.
\]
This is the orientable sphere group with cone orders $3,2,2,2,2$. The following direct covering argument avoids any assumption that the actual matrices act on a hyperbolic plane.

For any finite quotient of order $m$ retaining each of the five orders, the kernel is the fundamental group of a closed oriented surface of genus $1+m/3$. Start with the five-punctured sphere, use the regular cover given by the quotient and fill the punctures. The peripheral powers killed in filling are precisely all conjugates of the five order relations. Indeed the quotient acts regularly on sheets, so above an order-$e$ puncture every peripheral cycle has length $e$. The Euler characteristic is $-3m+m/3+4m/2=-2m/3$.

Send $P$ to a three-cycle of $S_3$, and independently send $A,B_0,C$ to any transpositions. The product forces $J$ to a transposition and the map is onto. These $2\cdot 3^3$ choices give nine different kernels since two surjections with the same kernel differ by an automorphism and all six automorphisms permute the transpositions. Each kernel has index six and genus three. Six is minimal for a torsion-free subgroup, since each cyclic group of order two or three must act freely on the cosets. Each kernel inherits compact convex core by finite index and is Zariski dense in the special orthogonal group by §13, connectedness of the algebraic special orthogonal group and the determinant character, which is the sign of the quotient.

## 3. The hexagon modulo two

Write $Q(z)=(z,z)/2$ using the divided integral form of §13. Set $V=\Lambda/2\Lambda$. Label the six directions by the edges
\[
 a=12,\ c=23,\ b=34,\ f=45,\ d=56,\ e=61
\]
of a hexagon, mapping each edge to the sum of its two coordinate vectors in $\mathbf F_2^6$. This identifies $V$ with the even-weight subspace. In both spaces the only relation is the sum of the six edges. The Gram matrix modulo two is the dot product there, since adjacent edges pair to one and opposite or separated edges to zero. All six have $Q=1$, so $Q$ is half the Hamming weight modulo two, by polarization. Each reflection reduces to the corresponding swap, since each $Q$ on an integral generator is odd. Thus the reduction is the faithful coordinate $S_6$.

This is also the full isometry group of the quadratic space. The polar radical is the all-ones line, whose generator has $Q=1$. Hence projection to the symplectic group of the four-dimensional quotient is injective, as adding the radical vector changes $Q$. There are $15\cdot8\cdot3\cdot2=720$ symplectic bases by successive choices. In this action $P=(153)(246)$ and $J=(14)(26)(35)$, with composition from right to left. The orders are retained.

## 4. The entire 2-adic closure

Let $O$ be the isometry group of the lattice over $\mathbf Z_2$, and $O^*$ the subgroup on which determinant equals the sign of the permutation modulo two. Then
\[
 \overline{\Gamma}^{\,2}=O^*,\qquad
 |\Gamma\bmod 2^k|=720\cdot 2^{10(k-1)}\quad(k\ge1).
\]
In particular the projected group fills the projective integral group at two. Indeed $-I$ is central of determinant $-1$ and trivial reduction, so $O=O^*\times\{\pm I\}$.

Each reflection meets the sign condition. At level $r\ge1$ the next kernel layer of $O^*$ injects additively by $I+2^r X\mapsto X\bmod2$. It has dimension at most ten. Preservation of $Q$ gives $(z,Xz)=0\bmod2$, so $(y,Xz)$ is alternating and descends to the four-dimensional symplectic quotient. This gives at most six parameters. The invisible maps into the radical have dimension five, reduced to four by the trace-zero condition from determinant one. Indeed projection onto the radical has trace one.

For the lower bound take the products of the actual reflections with directions $(b,c)$ and $(a,c)$. Each pair spans a unimodular plane over $\mathbf Z_2$, by its odd pairing. The product $M$ fixes the complement and on the plane has determinant one and trace
\[
 t=\frac{(v,w)^2}{Q(v)Q(w)}-2,
 \qquad t_{bc}=13,\qquad t_{ac}=43.
\]
On that plane $M^3=(t^2-1)M-tI$. Thus for the first pair $M^3=3I\bmod4$ on the plane and for the second $M^3=5I\bmod8$ there. This supplies the plane projection in layers one and two respectively. Squaring a representative at layer $r\ge2$ preserves its symbol at layer $r+1$.

Conjugation by the hexagon group now gives in every layer all projections
\[
 X_{v,w}(z)=(z,w)v+(z,v)w
\]
for two edges sharing a vertex in the complete graph. The five edges from a fixed vertex form a basis of $V$. Their ten unordered pairs yield independent symbols. Indeed the map $\wedge^2 V\to\operatorname{End}(V)$ in this display is injective. A bivector in its kernel contracts to zero with every functional annihilating the polar radical, so belongs to the exterior square of that one-dimensional radical, which is zero. This attains the upper bound at every step. Successive lifting proves the closure assertion.

## 5. Two families of surfaces from one statistic

The level $2^k$ kernel is a surface group of genus $1+240\cdot 2^{10(k-1)}$ by §§2–4. The nine smaller normal genus-three groups all have **the same** image at each such modulus, namely the kernel of the mod-two permutation sign, or equivalently the image of the integral determinant-one subgroup. At level two this is $A_6$. To see this, quotient the finite level image by the image of one kernel. This is a quotient of $S_3$ still mapping onto the signs. If it were $S_3$, the normal 2-group above reduction modulo two would map trivially and $S_6$ would surject onto $S_3$. But then the transpositions would map to transpositions, with disjoint ones necessarily mapping to the same one. The graph of disjoint pairs is connected, a contradiction. This proves the assertion, which alone does not address odd moduli.

## 6. No congruence level separates the nine groups

Here is a stronger argument from the three-reflection test suggested by Astra (terra). We give the finite-group step directly. There is no need to classify all the finite images.

**Claim.** For each of the nine quotients $\rho:\Gamma\to S_3$, the kernel has the same image as the even-word subgroup $\Gamma^+$ at every modulus. In particular these nine surface groups are noncongruence, even within $\Gamma^+$.

It suffices to show that $\rho$ cannot factor through a congruence quotient. Indeed the image under $\rho$ of the principal kernel at any level is then nontrivial and normal, hence contains the three-cycles. An even word can therefore be adjusted by an element of that principal kernel into $\ker\rho$.

Restrict to $U=\langle T_a,T_b,T_f\rangle$, using direction subscripts for the actual reflections. Its image is already $S_3$, since $F=PAP^{-1}$ projectively and conjugation by a three-cycle moves every transposition. The sign on $U$ is word parity.

Suppose this restriction factors modulo some integer. Keep a minimal nonempty set of prime-power coordinates giving the factorization. In the resulting finite image take the kernel of projection away from one chosen coordinate. Its image in $S_3$ is nontrivial and normal by minimality. Intersect with the preimage of $A_3$. The result maps onto $C_3$, and embeds into the chosen local image because all its other coordinates are trivial. It gives a normal subgroup $K$ of the local image with a surjection $\phi:K\to C_3$ on which all three generators act by inversion. Moreover $K$ consists of images of even words. We exclude this at each prime.

### Two, three and sixty-one

For $p\ne3$ any normal $p$-subgroup may be removed by passing to the quotient and replacing $K$ by its image, since the intersection with $K$ dies. In particular reduce first modulo $p$. At two the swap $12$ commutes with $34$ and $45$, so cannot invert the quotient.

At three the basis $b,a,f,c,d$ makes all three matrices upper triangular modulo three. Their diagonals are the three independent single sign changes on the first three coordinates. The required one-dimensional character over $\mathbf F_3$ is the product of all three signs. The diagonal quotient has order prime to three. Filter the unitriangular kernel by superdiagonals and the deeper congruence kernels by powers of three. The successive factors are subquotients of strictly upper triangular entries and of the conjugation module $\operatorname{End}(\Lambda/3)$ respectively. Every simple factor is a ratio of two coordinate characters, by the triangular flag and its dual. None is the required product. Intersecting this filtration with $K$ would give that product in some layer, a contradiction.

For odd $p\ne3$ the three reflections act trivially on the quotient by the span $W$ of $a,b,f$. Its Gram determinant is $366=2\cdot3\cdot61$. At 61 pass to the nondegenerate plane modulo its radical. The discarded kernel is a 61-group, since the radical is fixed and the action on the other outer quotient is trivial. The plane on $a,f$ has determinant $-32$, and $32$ is nonsquare modulo 61 by the supplementary law for two. Thus the plane is anisotropic. Its orthogonal group has order $2(61+1)$, prime to three, as seen by identifying the form up to scale with the quadratic field norm. The norm-one multipliers act transitively on unit vectors and a vector stabilizer has order two.

### All other primes

Now $W$ is nondegenerate and its orthogonal complement is fixed. The full triple acts irreducibly even over the algebraic closure. Any nonzero invariant subspace contains a direction by subtracting a reflected vector, and the nonzero pairings $6,6$ from $a$ give all directions. The even subgroup $R$ acts faithfully on the projective conic of isotropic lines of $W$. Indeed a projectivity trivial there is scalar, and the only scalar in $\mathrm{SO}_3$ is the identity. The conic is a projective line over $\mathbf F_p$: a diagonal ternary form represents zero with last coordinate one by intersecting two sets of $(p+1)/2$ values, then use the lines through that point. Thus $R\subset\mathrm{PGL}_2(\mathbf F_p)$. Here $K\triangleleft R$ and $\phi$ is invariant under $R$.

If $p$ divides $|R|$, an order-$p$ element fixes a unique point. Its conjugates cannot all fix the same point, since the full triple normalizes $R$ and would then preserve a line. With two such points at zero and infinity, powers give both elementary unipotent groups over the prime field, hence $R$ contains $\mathrm{PSL}_2(\mathbf F_p)$. Recall the short simplicity argument for $p\ge5$. The elementary generators are commutators with a diagonal element acting nontrivially on both root subgroups (choose $s$ with $s^2\ne1$ and diagonal $s,s^{-1}$). Thus this group is perfect. A nontrivial normal subgroup is transitive by double transitivity and faithfulness, so the quotient is an image of a solvable point stabilizer, hence trivial. Consequently $K$ intersects this simple subgroup in either the whole subgroup or the identity, leaving no map to $C_3$ since its index in $R$ is at most two.

Suppose $p$ does not divide $|R|$. The group cannot be cyclic. Its pair products $T_aT_b,T_aT_f$ have distinct fixed axes perpendicular to their two planes. Each plane is nondegenerate (determinants $-24,-32$), and the products have no fixed vector in their planes. A cyclic group of rotations of order prime to $p$ would have a common axis.

For completeness count fixed points on the conic over the algebraic closure. Each nonidentity element fixes exactly two points. Nontrivial stabilizers are cyclic by taking the multiplier in the affine group. If $e_i$ are their orders, one per exceptional orbit, then
\[
 \sum_i(1-1/e_i)=2-2/|R|.
\]
Two terms force both stabilizers to be all of $R$, the cyclic case. Thus there are three, giving in increasing order $(2,2,m),(2,3,3),(2,3,4)$ or $(2,3,5)$ by summing reciprocals.

Take an element of $K$ mapping nontrivially to $C_3$. Its two fixed points have stabilizer order divisible by three. Unless the list is $(2,3,3)$ these points belong to the same orbit. An element of $R$ interchanging them conjugates the element to its inverse, impossible by invariance of $\phi$. Here a map taking the first point to the second also takes the second back, since the two cyclic stabilizers coincide (each fixes both points).

In the remaining list the two pair products above must have orders two or three. Their traces on the moving planes are $10,34$ respectively by the formula of §4. Both must lie in $\{-2,-1\}$ modulo $p$. The first forces $p=11$ outside two and three, and $34=1\bmod11$ rules this out. This proves the claim.

In particular every finite congruence image sees the **same** subgroup for all nine kernels, even though their defining maps come from distinct regular degree-six coverings. This conclusion is independent of any strong approximation theorem.

## 7. The entire first cohomology in characteristic three

The stronger conclusion is
\[
 H^1(\Gamma^+,\mathbf F_3)=\mathbf F_3^3,\qquad
 H^1_{\rm cong}(\Gamma^+,\mathbf F_3)=0.
\]
Here the second space consists of characters factoring through some reduction of this integral representation. The intersection of the nine genus-three kernels is the characteristic mod-three homology kernel in $\Gamma^+$. It is a genus-19 surface group with exactly the same image as $\Gamma^+$ at every modulus.

First, $\Gamma^+$ is generated by $P,APA,AB_0,AC$ by keeping track of parity. In its abelianization $J^2=1$ gives $[P]+[APA]=0$ by writing $J=P(AB_0)(AC)^{-1}A$. Thus any character is determined by three values. Conversely, in the affine group of $\mathbf F_3$ make $A$ negation, $P$ translation by $p_0$ and $B_0,C$ the reflections $x\mapsto -x-b_0,-x-c_0$ respectively. The product $J$ is automatically a reflection. This realizes arbitrary translation values $p_0,b_0,c_0$ on $P,AB_0,AC$. The nine projective characters with $p_0\ne0$ are precisely §2 and span the dual. Their simultaneous map has image $\mathbf F_3^3\rtimes\{\pm1\}$ with inversion action, of order 54. Apply §2 to this quotient.

If a nonzero character factors modulo $N$, its extension to $S_3$ just constructed factors modulo $\operatorname{lcm}(4,N)$, since the latter principal kernel has determinant one. For $p_0\ne0$ or $b_0\ne0$ the first triple in §6 still surjects, ruling this out. It remains to treat $p_0=b_0=0,\ c_0\ne0$. Use instead the triple
\[
 U'=\langle T_a,T_c,T_d\rangle.
\]
The first two already map to different reflections. All three map to reflections by parity. The minimal-coordinate argument of §6 applies verbatim.

The Gram determinant of this triple is $5150=2\cdot 5^2\cdot103$. At two the edge $56$ commutes with $12,23$. At five the Gram matrix has rank one. The two reflections with $Q=5$ can act nontrivially on the radical, so use **all** graded pieces of the flag
\[
 0\subset\langle c,d\rangle\subset\langle a,c,d\rangle\subset V_5=\Lambda/5.
\]
The first space after zero is the radical of the triple and is invariant. The discarded kernel is a 5-group by triangularity. On these pieces $T_a$ acts respectively by $I,-1,I$, so becomes central and cannot invert the quotient.

At 103 the $a,c$ minor is $-205$ so its negative is $-1$ modulo 103, a nonsquare. The radical is fixed since all three denominators are units. The ambient orthogonal group of that plane has order $208$, prime to three.

At three the span is nondegenerate. In the model with form $-I_3$ take $a=e_1$, $c=e_2+e_3$, $d=e_1+e_2$. These have the required Gram matrix. The reflections generate the full signed permutation group. Indeed they give one coordinate sign change and two signed adjacent swaps, so conjugation supplies all coordinate signs. They fix the orthogonal complement. The congruence layers inside $\operatorname{End}(\Lambda/3)$ cannot contribute the determinant character. Restrict to the diagonal signs. The determinant uses all three, while matrix entries involve at most two. This restriction is semisimple by the order eight of the diagonal group. Thus $\phi$ must descend to the signed permutation image. Removing the normal diagonal 2-group there is legitimate, and the three sign changes act trivially by conjugation on the resulting quotient. This contradicts the required inversion by $T_a$.

At every remaining prime the triple acts irreducibly on its span by the connected nonorthogonality graph (the two pairings with $d$ are 20). The pairs $a,c$ and $a,d$ have plane determinants $-205,-380$, which can vanish at 41 and 19. At such a prime the corresponding product is a nonidentity unipotent, since its plane trace is two and it acts trivially on the quotient by the plane. Thus this case belongs to the order-divisible-by-$p$ argument of §6. In the tame case both planes are nondegenerate, and the traces are $43,78$. They cannot both belong to $\{-2,-1\}$ outside two and five, since $\gcd(44\cdot45,79\cdot80)$ has only those prime factors. The rest of §6 therefore applies.

Finally, if the simultaneous kernel in $\Gamma^+$ had smaller image at some modulus, the quotient of that finite image by the kernel image would be a nontrivial elementary abelian 3-group, giving a forbidden character. This proves the full assertion.

## 8. A separating tower invisible at every modulus

The linear conclusion of §7 has a nonlinear consequence. For **every** finite 3-group quotient of $\Gamma^+$ the kernel has full $\Gamma^+$ image at every modulus. Otherwise a congruence image modulo the kernel image would be a nontrivial finite 3-group. Such a group maps onto $C_3$ (use a maximal proper subgroup, which is normal of index three by the normalizer condition). This contradicts §7.

Set $G_0=\Gamma^+$ and recursively let $G_{j+1}$ be the subgroup generated by commutators and cubes in $G_j$. These groups are characteristic in $\Gamma^+$ and normal in $\Gamma$. Each quotient $G_0/G_j$ is a finite 3-group. Starting at $G_1$ of genus 19 the genera satisfy
\[
 g_{j+1}=1+(g_j-1)3^{2g_j}.
\]
Indeed this is the regular mod-three homology covering of a closed oriented surface. Thus all $G_j$ have exactly the same congruence images as $G_0$.

Yet $\bigcap_j G_j=1$. Here is a direct argument. Triangulate the genus-19 surface and lift the triangulation up the tower. A shortest essential closed edge path at any stage is simple, since at a repeated vertex one of the shorter loops would be essential. A nonseparating simple loop has nonzero mod-three homology by crossing it once, so cannot lift closed to the next stage. An essential separating loop cuts the surface into two sides of positive genus. In the mod-three homology cover every lift of this loop is nonseparating. Indeed the homology splits as the direct sum of the homologies $U,V$ of the sides. The lifted sides are indexed by the cosets of $U$ and $V$, with one lifted boundary circle for each pair of cosets since the loop has trivial homology. The adjacency graph is complete bipartite, with both parts of size greater than one. Deleting any one edge leaves it connected. Thus such a lift cannot lift closed once more.

Consequently the shortest essential edge length strictly increases in every two steps. Any essential loop upstairs projects to an essential loop of the same edge length downstairs, and equality of the two minima would contradict the preceding simple-loop argument. A fixed nonidentity element of $G_1$ has a finite edge representative and cannot survive. This proves separation.

Equivalently, the principal congruence kernels of $\Gamma^+$ map **onto every finite 3-group quotient** of $\Gamma^+$, while those very quotients separate its elements. Indeed for a principal kernel $D$ and a 3-group kernel $N$ the common image statement is $DN=\Gamma^+$. In particular the congruence kernel in the profinite completion surjects onto the entire pro-3 completion, by compactness applied to these simultaneous finite quotient conditions. No finiteness or classification result about the congruence kernel is needed.

## Checks and Mystery ledger · ej + tt

- Three independent targeted hand checks of §§1–5, §6 and §7 passed. Clarified the sign at two and the ambient plane order at 103. Astra (sol) also checked the ideal boundary folding. The cover and compactness deduction in §8 is the final author-side argument here and needs a separate cold read. These are research notes. There has been no priority audit for the hyperbolic geometry, the congruence results or abstract analogues for other thin groups.
- Settled. The twelve walls imply compact convex core. The presentation supplies nine minimal-index normal surface groups and a whole tower. There is no inference of a preserved hyperbolic plane. The representation is Zariski dense.
- Settled. The level-two hexagon determines the first layer. The two different plane traces seed the first and second lifts, so the 2-adic image has exactly the sign constraint.
- Settled. Invisibility at two persists at **all** moduli by two triple tests. Even the full separating 3-tower has this property. This does not say that every finite quotient is invisible or that the integral groups fail to be residually congruence. The two systems of finite quotients separate independently.
- Open. What is the full adelic closure at seven, including local images at odd primes and dependencies between primes? The section exclusions here do not compute it. How does the mechanism generalize beyond this representation? The proof uses the particular three directions twice.
- Geometric lead from Astra (sol), unverified. For adjacent normals $n,m$ try the projective quadrilateral with vertices $x,x+n,x+n+m,x+m$, then glue translates using the wall rules to build an embedded polygonal representative of the surface group. Check gluing, links and global embeddedness before claiming it. No embedded-surface statement is needed above.

## Reviewer attribution correction · 2026-12-16

The review credits to Sol and Terra came from OpenAI `gpt-6.3-astra`.
The launch prompts used the names.

- Sol, run `01a2690c-7794-7820-9765-e02eeea6bea6`. It started without the parent's conversation.
- Terra, run `01a2690c-77b0-74f1-8f66-01cc88f061b9`. It started without the parent's conversation.

See [the attribution audit](../2026-12-16-sol-terra-attribution-audit.org).
