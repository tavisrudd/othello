# C1447 · Recovering symplectic deformations from two ordinary graphs

**Lane**: `gem-mining` · 12 December 2026 · Research note, proposed extension for review

**Summary.** The graph forgets the point labels, all tangent coordinates and even the reduction map. It remembers the class of the pair function up to a common scalar and a residue semisimilitude. The embedded complex has a test using only double perpendiculars in the graph. This gives an explicit answer to Problem 1 of [BG] as posed in v1 and an all-field distinction between the two ring models. For even fields the graphs in the embedded complex include a projective line of nonzero classes modulo field automorphisms. No priority assertion. External full texts read end to end in this pass **0**. Both primary comparisons below are partial.

Use the notation and algebraic results of `2026-12-12-c1447-symplectic-rigidity-proof.md` §§0, 1, 5, 6a, 7, 9 and the elementary route to Theorem C cited there.

**Ranges and inputs.** For $n\ge2$ either graph recovers the equivalence class in §2. The distinction between the two ring models in §5 uses only $\kappa\notin\operatorname{im}\delta$ in vector dimension $2n\ge4$. For $n\ge3$ the classification in §4 uses
\[
 Z_{\rm emb}= B\oplus kf_{\rm Sp}\quad(p\ne2),\qquad
 Z_{\rm emb}= B\oplus kf_{\rm Sp}\oplus kR\quad(p=2).
\]
Here $f_{\rm Sp}$ is the first digit of the lifted symplectic pairing on orthogonal pairs. For even $q$, take $Q$ with polar form $\omega$, $A$ bilinear with diagonal $Q$, and $R(x,y)=\sqrt{Q(x)}\sqrt{Q(y)}+A(x,y)$. The partition and recognition arguments require neither imported conclusion.

## 1. Forget all coordinates

Write $k=\mathbf F_q$, $d=2n\ge4$, $V=k^d$ with standard symplectic form $\omega$ and $N_j=(q^j-1)/(q-1)$. Take **any** separately homogeneous antisymmetric function $f$ on orthogonal vector pairs, zero on dependent pairs. No cocycle conditions yet.

Vertices are $(x,a)$, $x\ne0$, $a\in V/kx$, modulo simultaneous scaling by $k^\times$. For calculations choose one representative of each projective point. Write $F_x$ for the fibre. Define the reflexive symmetric relation
\[
 (x,a)\ D_f\ (y,b)
 \quad\Longleftrightarrow\quad
 x\perp y\quad\text{and}\quad f(x,y)+\omega(a,y)+\omega(x,b)=0.
\]
The independent choices of representatives cancel. The simple graph $X_f$ is the complement of this relation and $Y_f$ restricts $X_f$ to pairs with $x\perp y$. Include tests inside one fibre. Omitting them would erase one hyperplane direction.

**Canonical partition.** There are $N_d$ fibres of size $s=q^{d-1}$. Put $u=q^{d-2}$ and $v=sN_d$. A row of $D_f$ meets $N_{d-1}$ fibres in $u$ vertices each. Two distinct rows based at the same $x$ meet in $u N_{d-2}$ entries. Indeed the common test directions belong to $x^\perp\cap(a-a')^\perp$, of dimension $d-2$. Rows based at different points meet in $q^{d-3}N_{d-2}$ entries, since the two equations in each common test fibre are independent. Thus both graphs are divisible design graphs. The table gives degree and common-neighbour counts for distinct vertices.

| Graph | Degree | Same fibre | Different fibres |
|---|---:|---:|---:|
| $X_f$ | $v-uN_{d-1}$ | $v-2uN_{d-1}+uN_{d-2}$ | $v-2uN_{d-1}+q^{d-3}N_{d-2}$ |
| $Y_f$ | $(s-u)N_{d-1}$ | $(s-2u)N_{d-1}+uN_{d-2}$ | $(s-2u+q^{d-3})N_{d-2}$ |

For $Y_f$ take complements only inside the common test fibres. In each row of the table the same-fibre count is larger, since $s-2u\ge0$ and $u>q^{d-3}$. This recovers the partition from either graph, even for $q=2$. Between fibres, including a fibre with itself, the $X_f$ block is incomplete exactly for $x\perp y$, and the $Y_f$ block is nonempty exactly then. Thus either graph recovers the other and $D_f$. The parameters even recover $q$ and $d$ within the construction, since $N_d-1=qN_{d-1}$ and $N_d-s=N_{d-1}$.

## 2. Exact isomorphism test

For an invertible semilinear $g$ with
$\omega(gx,gy)=m\,\tau(\omega(x,y))$, put
\[
 (g_* f)(gx,gy)=m\,\tau(f(x,y)).
\]
Write $B=\{\Phi_h\}$ with $\Phi_h(x,y)=\omega(h(x),y)+\omega(x,h(y))$ and homogeneous heights $h(x)\in V/kx$. Replacing $g$ by a scalar multiple gives the same transport.

**Theorem.** At fixed $q,d$, $X_f\simeq X_{f'}$ iff $Y_f\simeq Y_{f'}$ iff
\[
 f'=\lambda g_* f-\Phi_h
\]
for some $\lambda\in k^\times$, $g$ as above and height $h$. Every isomorphism acts by
$(x,a)\mapsto(gx,\lambda ga+h(gx))$.

*Proof.* The induced residue permutation preserves orthogonality. Projective lines are double perpendiculars of distinct points, so the fundamental theorem of projective geometry gives a semilinear $g$. Pulling the form back and undoing the field automorphism gives a form with exactly the same orthogonal hyperplanes. Its representing endomorphism relative to $\omega$ fixes every point projectively and is scalar. Transport the source by $g$ and assume the residue map is the identity.

In $F_x$ the neighbourhoods for $D$ cut by vertices of $F_y$, for a fixed $y\perp x$, are all level sets of $\omega(-,y)$. This holds also at $y=x$. These are all affine hyperplanes of the fibre, each parallel class individually preserved, since $x^\perp\simeq(V/kx)^*$. Hence each difference vector maps to a parallel vector, by intersecting all hyperplanes through the two points. A bijection with this property is a scalar plus translation. Subtract its value at zero, write the resulting map as $a\mapsto c_a a$ on nonzero vectors and compare two independent vectors using their difference. A third independent direction handles proportional vectors. This argument includes the binary case.

For distinct orthogonal $x,y$ the two evaluations in the defining equation range independently over $k$. On the zero set their sum is fixed. Varying one and compensating with the other forces $\lambda_x=\lambda_y$. The residue orthogonality graph is connected since any two nonorthogonal points have a common perpendicular point. This gives one scalar. Substitution gives the stated sign and proves sufficiency. ∎

## 3. A test expressed in the graph

Use $S^D$ for all vertices $D$-related to every vertex of $S$. Take vertices $P=(x,a),Q=(y,b)$ with different residues and set $L=\langle x,y\rangle$. For each $0\ne t\in L^\perp$ the common perpendicular vertices over $t$ solve two independent affine equations in their height $c$. Since every such $t$ occurs, the residue of any vertex in $\{P,Q\}^{DD}$ lies in $(L^\perp)^\perp=L$. For $z=\alpha x+\beta y$ the remaining condition on height $e$ is precisely
\[
 \omega(t,e-\alpha a-\beta b)
 =-f(t,z)+\alpha f(t,x)+\beta f(t,y)
 \qquad(t\in L^\perp).
\]
Consequently each projective $z$ contributes either zero or exactly $q$ vertices, according as the right side fails or succeeds to be linear in $t$. Here $V/L\simeq (L^\perp)^*$ and $|L/kz|=q$. The two endpoints always contribute.

**Recognition within this family.** The pair function belongs to $Z_{\rm emb}$ iff every $D$-related pair in distinct fibres has exactly $q(q+1)$ double perpendiculars. Indeed these pairs range over every totally isotropic line. Homogeneity gives precisely the basis tests of §0 of the symplectic proof. The condition is independent of the chosen heights. This is a recognition test on graphs already presented by pair functions. It does not assert that every divisible design graph with those parameters has such a presentation.

In fact, one arbitrary lifted pair over any basis of each such line suffices. A failed line gives at most $q^2$ double perpendiculars. In characteristic two, for $f=a f_{\rm Sp}+b R+\Phi_h$ and a **nonisotropic** line, the count is exactly $2q$ if $b\ne0$, versus $q(q+1)$ if $b=0$. For $\alpha\beta\ne0$ the extra term up to sign is $b\sqrt{\alpha\beta\omega(x,y)}\sqrt{Q(t)}$, nonlinear because $L^\perp$ is nondegenerate of dimension at least two. Thus the graph detects the exceptional coefficient's vanishing without recovering coordinates.

## 4. Classification

On the quotient by $B$, transport acts on the coefficients of the two displayed generators by $\tau$ alone. Here are the checks.

* Write $g=M\tau$. Take any invertible lift $\widetilde M$ over the length-two Witt ring. With $J$ the standard symplectic matrix, let $E$ be the digit of $\widetilde M^tJ\widetilde M-[m]J$. For $u=gx$ define $H$ by $\widetilde M[\tau x]=[u]+p\widetilde{H(u)}$. Here the digit sends $p[c]$ to $c$. Thus $H$ is homogeneous and the field automorphism acts on digits by $\tau$. Evaluate the same lifted pairing by expanding either the vectors or the matrix. For $v=gy$, $x\perp y$, this gives
  \[
  f_{\rm Sp}(u,v)+\Phi_H(u,v)
   =m\tau(f_{\rm Sp}(x,y))+(M^{-1}u)^t E(M^{-1}v).
  \]
  The matrix difference is alternating over the ring, hence so is $E$, even in characteristic two. Write the resulting alternating matrix as $U-U^t$ with $U$ triangular. Taking $\omega(Tu,v)=u^tUv$ gives this term as $\Phi_T$. Thus $g_*[f_{\rm Sp}]=[f_{\rm Sp}]$.
* In characteristic two use $Q'(gx)=m\tau Q(x)$ and $A'(gx,gy)=m\tau A(x,y)$. They are admissible for $\omega$ and the product of the two square roots picks up $m$. Apply choice independence in §7 of the symplectic proof. Thus $g_*[R]=[R]$.

For $n\ge3$, apply the embedded theorem. For **each** graph family, with the test of §3 imposed, the isomorphism types are

* odd characteristic · $0$ and $f_{\rm Sp}$,
* characteristic two · $0$, $R$, and $f_{\rm Sp}+tR$ for one $t$ per Frobenius orbit in $k$.

Every field automorphism occurs by entrywise transport. The count for $q=2^j$ is $2+j^{-1}\sum_{i=0}^{j-1}2^{\gcd(i,j)}$. In particular the four binary types are $0,f_{\rm Sp},R,f_{\rm Sp}+R$. The last has the class identified by the orthogonal calculation in §7. This labels a pair function, without identifying all vertices with points of a quadratic variety over a ring.

The kernel of the action on residue points has size $q^{n(2n+1)}$ for a nonzero class, and $q-1$ times that for zero. Indeed the isomorphism equation fixes the scalar to one for a nonzero class, and for each admissible scalar the solutions form a torsor under $\ker\Phi$ (§9). The image is exactly the stabilizer in the projective semisimilitude group of the projectivized class, with all elements allowed at zero.

## 5. The ring graphs and Problem 1

Take the finite commutative ring $K$ of [BG], radical $J=(r)$, $J^2=0$ and $K/J=k$. Identify $J^d$ with $V$ by $x\mapsto r\widetilde x$, independent of the lift. In the notation of [BG, §3], $C(H,u)$ is exactly the reduction fibre of $[u]$ for **every** hyperplane $H$ complementary to the line spanned by $ru$ in $J^d$. Every vertex reducing to the same projective point has a representative $u+h$, $h\in J^d$. Rescaling by $1+rs$ moves $h$ by $sru$, giving a unique representative with $h\in H$. To implement [BG, §4, Problem 1], normalize the first nonzero coordinate of each residue representative to one. Lift it with the same pivot equal to one, then take the hyperplane where the **increment** has zero pivot coordinate.

Even if all hyperplanes are required to be different, identify $V$ linearly with $E=\mathbf F_{q^d}$. Choose a $k$-linear functional $\ell$ with $\ell(1)=1$. For each projective $x$ use any lift $u_x$ of a representative and take
\[
 H_x=\{r\widetilde z:\ell(z/x)=0\}.
\]
This is well defined on projective $x$ and excludes $ru_x$. If two such kernels agree their functionals are proportional, and $\ell(cz)=0$ for every $z$ implies $c=0$. Hence the projective labels agree. All hyperplanes occur exactly once.

For $k[\epsilon]/\epsilon^2$ write a vertex as $[x+\epsilon a]$. For $W_2(k)$ write it as $[[x]+p\widetilde a]$ with inner brackets denoting Teichmüller lifts. The residual unit ambiguity is precisely the height quotient and simultaneous scaling. Expanding the pairing shows that [BG]'s nonzero and nonzero-radical adjacency conditions give $X_f,Y_f$ respectively, with $f=0$ and $f=f_{\rm Sp}$ in the two rings. In particular the mixed-characteristic model exists also for nonprime $q$.

**These two models are nonisomorphic in each family for all $n\ge2$.** If $f_{\rm Sp}\in B$, §1 of the symplectic proof identifies its defect on *every* $L^\perp$ with pairing against the negative carry. Perfect duality identifies the negative projective carry with $\delta h$ on *every* line, contradicting C1444 Theorem C at $d\ge4$. Now apply §2. For prime $q=p$ this includes [BG]'s Examples 1 and 2 at every allowed rank. No rank-two exhaustion of the embedded complex is needed.

## 6. Comparison and checks

* **[BG] partial.** A. Bhowmik and S. Goryainov, [Divisible design graphs from symplectic graphs over rings with precisely three ideals](https://arxiv.org/abs/2412.04962), arXiv:2412.04962v1, cached as `arXiv:2412.04962`, SHA-256 `5812a6326390ee53e1d125d8a1ddebde522a63bb997e85110501afe0077985f4`. Read the vertex and graph definitions, Theorems 1–2, Examples 1–2 and the following comparison, §3 passage preceding and defining $C(H,u)$ and Corollary 1, §4 Problem 1. Their introduction reports the non-isomorphism computation at $q=p=2$, $d=4$. Problem 1 asks for the partition, not for an isomorphism theorem. Our counts derive the parameters independently. No claim about their intervening proofs or a later version.
* **[IK] partial.** K. Ishizuka and H. Kharaghani, [Auxiliary matrices and decompositions of affine divisible design graphs](https://arxiv.org/abs/2611.36235), arXiv:2611.36235v1, cache `arXiv:2611.36235`, SHA-256 `0b8d32b8c593e56801f22ed2f7f28a7159e2deee46439bf528edca7325ce8a65`. Read abstract through the decomposition discussion and §2.5, screened text for symplectic and isomorphism terms. The parallel-class gluing perspective is established. Our $Y$ uses the inequality rule including diagonal blocks, and the residue incidence matrix has nonzero diagonal. Do not claim a new general design construction. The antecedents in [IK, §2.5, refs. 14–15] are **secondary only**, via that passage.
* **Follow-up.** The slides were recovered after this review. See `2026-12-12-graph-priority.md` for the primary comparison, journal access gap and further checks. The explicit partition claim refers to [BG] v1.
* Independent targeted mathematical check of the proposed statement by a fresh Astra worker supported the reconstruction, including small fields and the semisimilitude action. The subsequent blind read of §§1–5 in `2026-12-12-graph-referee-astra.md` recommended minor revision. All four exposition changes are incorporated here. The gluing extension is separate.

## Mystery ledger · ej + tt

* **Settled.** Identical counts hide the deformation because any two different residue tests are independent. A second perpendicular operation recovers the local line equations. On nonisotropic lines it even separates the exceptional direction from the ring models.
* **Settled.** The whole marked coefficient plane does not survive as individual labels. The invariant for a nonzero class is its projective point up to the field automorphisms. The proof also determines the kernel and image on residues.
* **Open.** Does a broader intrinsic class of affine-design gluings admit the pair-function presentation? Arbitrary matching permutations need not be translations in compatible coordinates. This note assumes that presentation. See `2026-12-12-graph-gluing.md` for a sufficient and necessary test in a wider class. The rank-two reconstruction works, but the rank-two embedded classification remains outside the imported theorem.
* **Open.** Independent prior treatment of the partition or all-rank ring comparison, in the journal version or elsewhere, and fresh review of the assembled argument. No global novelty conclusion.
