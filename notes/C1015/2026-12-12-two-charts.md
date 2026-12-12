# C1015 · Reconstructing a regular hyperoval after one deletion

12 December 2026 · Private proof candidate. Two external works used in part, zero read in full for this note. No priority claim.

## The result to test

Let $q=2^d$, $d\ge3$. Over $\mathbf F_q$ take
$P_t=[1:t:t^2]$ for finite $t$, $P_\infty=[0:0:1]$ and $N=[0:1:0]$.
Delete any one point from this regular hyperoval. Keep the labels on the remaining points and the lists of disjoint pairs whose secants meet at each external point, meaning a point of the reference plane outside the original hyperoval. Retain each list as an individual block, removing the pair containing the deleted vertex. In a realization over an arbitrary field $K$, require an arc and the prescribed concurrences only.

**Claim.** Every such realization is the indicated deletion up to a projectivity and a field embedding $\mathbf F_q\hookrightarrow K$. Conversely every such embedding works. The deleted point is uniquely recoverable with the prescribed incidences. For a fixed labelling there are exactly $d$ projective classes whenever a realization exists.

This concerns the full design. A single near-factorization on nine points has no such implication. For instance, over $\mathbf F_9$ the points $[1:t:t^2]$ give a near-factorization by $u+v=2h$ missing $h$, with four parallel chords per direction. Their nine directions cannot extend to a tenth point since the lines through $P_h$ of slopes $2h$ are the distinct tangents, which are not concurrent. Equivalently the gains in these coordinates are all $-1$ and their triangle product is $-1$.

The action of fractional linear substitutions on the conic extends by the symmetric square and fixes $N$. Thus the two cases are deletion of $N$ and deletion of $P_\infty$. Check the design in the reference field. Translation $t\mapsto t+a$ pairs finite labels with center $[0:1:a]$ for $a\ne0$. In the first case the same holds in the coordinate $1/t$ by interchanging the outer coordinates. These two families of $q-1$ matchings alone suffice in the first case.

## 1. A translation family forces additive lifts

For any arc of even size at least six with one center for each color of a one-factorization, rescale its vertex representatives $U_i$ so that the center of edge $ij$ is $[U_i+U_j]$. Here is the product argument of Blokhuis–Marino–Mazzocca in the needed generality. A center is off the arc by the other pairs. Two colors cannot share a center, since the edges through any vertex have different partners. No other center lies on that edge. Write the center as $[E_i+b_{ij}E_j]$ before rescaling. For a triangle take its three representatives as basis. Project from $i$ and multiply the coordinate ratios $j/k$ of all other vertices outside the triangle. This gives the product for all centers except the colors of $ij,ik$, since the partners of $i$ exhaust the other vertices. The color of $jk$ contributes $1/b_{jk}$. Multiplication of the three cyclic formulas cancels each remaining center and each outside vertex. Thus $b_{ij}b_{jk}b_{ki}=1$. Set $U_i=b_{0i}E_i$ for $i\ne0$ and $U_0=E_0$.

For the translation colors on the additive group of $\mathbf F_q$, any four distinct labels summing to zero have equal opposite colors. Their four lifts sum to zero. Indeed for lifts $u,v,w,z$, the relations $u+v\parallel w+z$ and $u+w\parallel v+z$ give $z=-u-v-w$ by independence of the first three. For three binary-independent labels $a,b,c$, compute $U_{a+b+c}$ using $a+b,c$ and $a+c,b$. This gives $2(U_b-U_c)=0$, forcing characteristic two. Now $U_t=A+L(t)$ with $L$ additive, by using the quadruple $0,a,b,a+b$. The statement at repeated or zero arguments follows from characteristic two.

## 2. Two reciprocal additive charts

Work over an algebraic closure of $K$ in characteristic two, identifying the abstract labels with a copy of $\mathbf F_q$. Suppose the vectors
\[
 U(t)=A+\sum_i B_i t^{2^i},\qquad V(w)=E+\sum_i F_i w^{2^i}
\]
satisfy $U(t)\parallel V(1/t)$ for $t\ne0$. Each family spans dimension three, and $A,E$ are independent. These are the general additive charts with constants, since the $d$ powers are linearly independent as functions by degree and the space of scalar additive maps has dimension $d$ over the closure. Indices are cyclic modulo $d$.

**Lemma.** For some $i$, the first chart has precisely its two consecutive terms $B_i,B_{i+1}$ nonzero, and $A,B_i,B_{i+1}$ form a basis with $B_{i+1}\parallel E$. Here parallelism between nonzero vectors means proportionality.

Expand $U(t)\wedge V(1/t)=0$ modulo $t^{q-1}-1$. A nonzero difference of two powers has a cyclic run of consecutive ones, uniquely specifying its ordered pair. The positive and negative single powers also occur from the constant terms. Thus
\[
 B_i\wedge E=B_{i+1}\wedge F_i,\qquad A\wedge F_i=B_i\wedge F_{i+1}.
\]
Also $B_j\wedge F_i=0$ when $j\notin\{i-1,i,i+1\}$. These formulas include $d=3$, where the last restriction is empty.

Choose $B_i$ outside $H=\langle A,E\rangle$. Then $F_i$ is nonzero in $\langle B_i,E\rangle$. It cannot lie along $E$ by the second equality, so belongs also to $\langle A,B_i\rangle$ and is proportional to $B_i$. The reverse implication holds with the charts interchanged. Now $B_{i+1}$ lies in $\langle B_i,E\rangle$ with nonzero $E$ coefficient and $F_{i+1}$ in $\langle B_i,A\rangle$ with nonzero $A$ coefficient. Neither can be outside $H$, since then they would be proportional. Hence they lie along $E,A$ respectively.

At $i-1$ the two equations are
\[
 B_{i-1}\wedge E=B_i\wedge F_{i-1},\qquad
 A\wedge F_{i-1}=B_{i-1}\wedge F_i .
\]
The first equality puts $B_{i-1}$ in $\langle B_i,E\rangle$ and the second puts $F_{i-1}$ in $\langle B_i,A\rangle$. If either is outside $H$, both must lie along $B_i$, contradicting the first equality. Inside $H$ they lie along $E,A$ or vanish, so the two equalities force both to vanish. For each remaining index $j$, both coefficients lie along $B_i$ or vanish by the nonadjacent equations. A nonzero one would force $B_{j+1}$ nonzero along $E$. That successor is either another remaining index or $i-1$, impossible. This proves the lemma.

After a change of basis the first chart is $[1:t^{2^i}:t^{2^{i+1}}]$ and $E$ is the point at infinity. This proves the case of deleting $N$, by §1 applied twice.

## 3. Recovering the second chart when a conic point was deleted

Write the first chart as $p_s=A+L(s)$ and let $n$ represent the retained nucleus label. For $r\ne0$, pair nonzero offsets $u,v$ by $1/u+1/v=1/r$. This omits precisely $r$ among the nonzero offsets. For every $s$ the chords on labels $s+u,s+v$ concur on the line joining $p_s$ to $n$. Indeed in the reference model their intersection with this line has coordinates $[1:s+r:s^2]$, since $uv/(u+v)=r$. These are among the prescribed concurrences.

Put $W=\operatorname{span}_K L(\mathbf F_q)$, of dimension two or three. For each offset pair set $U=L(u), V=L(v), D=U+V$, and denote determinants by brackets. The intersection has representative $p_s+\lambda n$ since $n$ is off the chord. Solving for $\lambda$ gives
\[
 \lambda=\frac{[p_s,U,V]}{[n,p_s+U,D]} .
\]
Both numerator and denominator are nonzero by the arc condition. Compare with another pair at the same $r$, using primes for its vectors. Cross multiplication gives a quadratic polynomial in $p_s$ vanishing on $A+L(\mathbf F_q)$. Taking two finite differences in additive directions kills terms of degree at most one. The resulting bilinear form vanishes on $W\times W$ by linearity. In detail, for $x,z\in W$ it gives
\[
 [x,U,V][n,z,D']+[z,U,V][n,x,D']
 =
 [x,U',V'][n,z,D]+[z,U',V'][n,x,D].
\]

**Exclude dimension three.** Evaluate that form at $n,z$ for arbitrary $z$. This gives
\[
 [n,U,V]\,[n,z,D']=[n,U',V']\,[n,z,D].
\]
Choose $u,v$ with $[n,U,V]\ne0$, possible in dimension three, and set $r=uv/(u+v)$. Thus every $D'$ for this $r$ lies in $\langle n,D\rangle$. But the sums $u'+v'$ for this $r$ span $\mathbf F_q$ over $\mathbf F_2$. Indeed they are exactly $r/(t^2+t)$ for $t\ne0,1$, by writing $1/u'=t/r$. The nonzero values $t^2+t$ form the nonzero trace-zero elements (the map has kernel of size two and trace vanishes). If their reciprocals lay in a hyperplane, adjoining zero would give that entire hyperplane by size. Its monic root polynomial would be
\[
 X^{q/2+1}\operatorname{Tr}(1/X)=\sum_{i=0}^{d-1} X^{q/2+1-2^i},
\]
where $\operatorname{Tr}$ is the absolute trace polynomial. The term of degree $q/2-1$ cannot occur in a scalar multiple of $\operatorname{Tr}(aX)$ for $a\ne0$, the polynomial of any binary hyperplane. This uses $d\ge3$. Additivity now places $W$ in $\langle n,D\rangle$, a contradiction.

**In dimension two, $n\in W$.** The numerators are independent of $s$, since $L(s),U,V\in W$. Subtract the cross-multiplied identity at $s=0$ from that at any $s$ and extend linearly to $z\in W$. The result is
\[
 [A,U,V]\,[n,z,D']=[A,U',V']\,[n,z,D].
\]
For distinct pairs of this color the sums are different, since their sum determines their product. The vectors $D,D'$ are independent, since $A,A+D,A+D'$ represent three arc points. Taking $z=D$ proves the assertion.

**Invert the parameter.** Choose affine coordinates with $W$ at infinity, $A$ the origin and $n$ vertical. Write $L(u)=(x_u,y_u)$ in these coordinates, with all $x_u$ distinct by the arc condition. For nonzero $w$ define
\[
 Z(w)=\left(1/x_{1/w},\,y_{1/w}/x_{1/w}\right).
\]
The slope of $Z(w)Z(w')$ equals the intercept on the vertical axis of the original chord for $u=1/w,v=1/w'$. It depends only on $w+w'$ by the concurrence at $s=0$. No three of the $Z$ are collinear since the coordinate change interchanges two homogeneous coordinates. Every four distinct nonzero labels summing to zero therefore form a parallelogram by their two independent pairs of parallel sides. Thus $\Delta(a)=Z(w+a)+Z(w)$ depends only on $a$ whenever both arguments are nonzero. Distinct pairs of the same difference are disjoint. These differences are additive by telescoping along $w,w+a,w+a+b$ with none zero. Hence $Z(w)+\Delta(w)$ is independent of $w\ne0$. Assign that value to $Z(0)$ to extend the affine additive chart.

Return to homogeneous coordinates $[1:x:y]$. The reciprocal lift is $(Z_1(w),1,Z_2(w))$, so its constant $E$ is independent of $A=(1,0,0)$. Both charts span dimension three since their common projective points already contain an arc of size $q-1$. The lemma applies. Since $B_{i+1}$ lies along $E$, its $x$ coordinate is nonzero. The $x$ coordinate of $B_i$ must be zero: otherwise $F_i\parallel B_i$ would contradict the constant middle coordinate in the reciprocal lift. Thus $B_i$ represents exactly $n$. This proves the second case.

## 4. Descent, uniqueness and scope

For any retained vertex $p$, take a block missing $p$ obtained by deleting the pair from $p$ to the missing vertex in the reference hyperoval. Its other pairs determine the center by two secants. The line through that center and $p$ must contain the missing vertex. Two different retained vertices give different lines in the recovered model, so their intersection determines the missing vertex over $K$. Such blocks exist because the reference secant has $q-1$ external points. Every external point pairs the vertices. At each hyperoval point the other $q+1$ vertices already account for every line through it.

Now normalize the four labelled points $P_0,N,P_\infty,P_1$ to the coordinate frame. The change of frame is defined over $K$ and unique. The finite coordinates are exactly $[1:t^{2^i}:t^{2^{i+1}}]$, so $K$ contains $\mathbf F_q$ and the $d$ embeddings give distinct labelled projective classes. Conversely all these embeddings work. For $q=8$ this settles both regular full deletion problems without relying on the census or an elimination certificate. It does not deduce balance from an arbitrary single near-factorization.

## 5. Fewer prescribed blocks suffice · ej + tt

**Two binary bases and one extra direction suffice for a conic.** When the nucleus is deleted, retain the $d$ translation matchings for a binary basis in each of the two reciprocal coordinates, and one further translation matching for the sum of the first two basis elements in the first coordinate. Thus at most $2d+1$ blocks of $q/2$ pairs recover the entire labelled conic. At $q=8$ this uses seven of the 63 blocks. This is an upper bound. No minimality is claimed.

Here is a replacement for §1 under these sparser hypotheses. Regard the labels as a binary cube. In direction $i$ denote the common center of its parallel edges by $C_i$. For a representative at one endpoint of an edge there is a unique representative at the other whose difference lies along $C_i$. The center is off the arc and the two endpoints are distinct. For directions $i,j$ the line $C_iC_j$ avoids every vertex, since through a vertex the two partners are different. In any square normalize all four representatives by the linear functional cutting out that line, fixing the initial representative. This realizes the edge transport around the square with no change of scale. Every closed walk reduces by swapping adjacent different steps and cancelling repeated steps. Transport therefore gives well-defined lifts throughout the cube.

Each square is now an affine parallelogram. Indeed the two differences around either pair of opposite edges agree when oriented from bit zero to bit one, by independence of $C_i,C_j$. Hence the lifts have form
\[
 A+\sum_i \epsilon_i B_i,\qquad \epsilon_i\in\{0,1\}.
\]
In characteristic different from two the diagonals of each square on the first two directions meet at the projective point represented by its midpoint. For the squares based at $0$ and at the third basis label these vectors are $A+(B_1+B_2)/2$ and $A+B_3+(B_1+B_2)/2$. They cannot represent the same point. Otherwise the first midpoint would represent $C_3$, yet it lies on the diagonal through the zero label and the label with bits one and two, whose secant cannot contain $C_3$ by the arc condition. The extra matching requires that very coincidence. In characteristic two both coordinate systems already give the required affine additive charts. Apply §2.

**Deletion of a conic point.** In the first translation family take the same $d+1$ directions. For the other concurrences of §3 it suffices to take every $r\ne0$ at just the labels $s$ of binary weight at most two in this basis. Indeed the mixed differences at zero on two basis directions require only those labels. The diagonal of the polar form is automatically zero. Bilinearity therefore gives the entire identity on $W$. The dimension-two argument needs only weight zero and one. The final slope argument needs only weight zero. This gives at most $d+1+(q-1)(1+d+\binom d2)$ blocks.

**Descent with only the selected blocks.** Section 4 needs two different omitted labels. With the nucleus deleted, the two translation families omit $P_\infty$ and $P_0$ respectively. With $P_\infty$ deleted, the finite translation family omits $N$ and an $s=0$ block omits $P_r$ for $r\ne0$. Select one block of each kind. Each has at least two pairs, so both centers are defined over $K$. Joining each center to its omitted label gives two different lines by the reconstructed model over the closure. Their intersection descends the missing vertex to $K$. Frame normalization gives all remaining incidences without assuming any additional concurrence.

## Review and mystery ledger

A cold mathematical referee read the full-design proof at revision 2d9da2e1c and recommended acceptance after minor revisions, without a priority verdict. The definition of a block, predecessor equations, additive extension and order of descent were clarified. A second independent referee at 21f81ceed accepted the sparse argument subject to minor revision. The descent paragraph now uses only the selected blocks. The polarization formula, spanning condition and characteristic-zero case are explicit. The old order-ten priority question and this reconstruction question are distinct. The obstruction in §1 explains why a third binary direction is useful. Sharp block counts and the history of this reconstruction remain open. The simultaneous recovery of an entire subfield uses the overlap of the two coordinate systems, even though one translation family alone allows many additive maps.

## Sources and priority boundary

External sources read in full for this proof: zero. The trigger was the private comparison in `~/Downloads/C1015-comparison.md`, §§1 and 3 (partial). Blokhuis–Marino–Mazzocca, arXiv:1304.3617v1, §2 Lemma 3 (partial, cache SHA-256 `e99476de7becd4a901b3235fb342fcd1869f5555e6902a5f502ec0ab8430d903`), motivates §1. The proof above supplies its own arbitrary-field justification. Giulietti–Montanucci, arXiv:math/0601488v1, Def. 5.2, Thm. 5.3 and §5.2 (partial, cache SHA-256 `feb9f148d51c22df3f9ba35867137a0870ca220b1b233c03b0319de720c263f9`), cover a single chosen factorization in finite even order at the stated small sizes. They allow an exceptional eight-arc. This argument links different factorizations on overlapping point sets. Its priority needs a separate comparison against representation and embedding results for regular hyperovals, their secant incidence structures and punctured arcs.
