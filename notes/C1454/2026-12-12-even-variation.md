# C1454 · The resonant scalar variation retains every occupation

12 December 2026 · Private research. Use C1449 `2026-12-12-oscillatory-rank.md` §§2–5 and C1450 `2026-12-12-scalar-cauchy.md` §§2–6. No genericity or independence assumptions on the positive lengths. This supplement completes the even finite local case left out of C1450. No global group or priority claim.

## 1. Result

Use the lengths $w_i>0$ in $n$ independent uniform planar directions, project their sum to $X=\sum w_i\cos\theta_i$, and put $G(s)=\mathbb E(s-X)^{-1}$. There are $n_j$ lengths of size $a_j$ for the various distinct $a_j$. Write
\[
 D=\prod_j(n_j+1),\quad b=[x^{\lfloor n/2\rfloor}]\prod_j(1+x+\cdots+x^{n_j}),
 \quad q_\lambda=\#\left\{k:\sum_j(n_j-2k_j)a_j=\lambda,\ 0\le k_j\le n_j\right\}.
\]
Consider the minimal homogeneous scalar equation over $\mathbb C(s)$ for $G$, of order $D-b$ by C1450. Let $M_\lambda$ denote positive local monodromy on its solution space about a finite point $\lambda$.

For **even** $n\ge2$,
\[
 (M_\lambda-I)^2=0,\qquad \operatorname{rank}(M_\lambda-I)=q_\lambda .
\]
Thus there are $q_\lambda$ unipotent blocks of size two and $D-b-2q_\lambda$ of size one. This includes $\lambda=0$ and $n=2$. For odd $n$ C1450 gives $q_\lambda$ copies of $-1$ and the other eigenvalues $+1$, semisimply. In particular
\[
 \boxed{\operatorname{rank}(M_\lambda-I)=q_\lambda\quad\text{for every }n\ge1.}
\]
A complex point outside the finite real signed sums is included by taking $q_\lambda=0$. An apparent pole is allowed.

## 2. Two exclusions in the original system

In the derivative-count basis of C1450 let $K_{kk}=|k|$ and let $A$ have entries $(n_j-k_j)a_j$ one step up from row $k$ in component $j$, and $k_ja_j$ one step down. The original Bessel system and its dual are
\[
 Y'=(A-K/t)Y,\qquad Z'=(-A^t+K^t/t)Z .
\]
Neither admits a nonzero solution equal to a scalar exponential times a rational vector when $D>1$. For the first system the first coordinate of any nonzero solution is nonzero as a function and has minimal scalar order $D$ by C1449 §§3–4. Indeed the rational row of any lower order relation on that solution would have a nonzero kernel vector, and hence be zero, contrary to independence of the first $D$ rows. For the dual, if $Z=e^{ct}v(t)$, the nonzero row $v^t$ times a primal fundamental matrix has a constant kernel of dimension $D-1$ since $Z^tY$ is constant. This contradicts the same separation lemma. Rotation of the independent variable transfers the statements from ordinary to modified Bessel.

The C1450 system on the $s$ line is
\[
 (sI-A) W'=(K-I)W. \tag{1}
\]
Its solution space projects by first coordinate onto that of the minimal scalar equation, with a kernel consisting of $b$ polynomial solutions. If $\lambda$ is not a signed sum then (1) is ordinary. At a signed sum let $P$ denote the spectral projection of $A$ at $\lambda$ and put $q=\operatorname{rank}P=q_\lambda$, $r=n/2$. The single-flip identity of C1450 §2 gives $PKP=rP$.

## 3. A missing logarithm would give a dual exponential

The dual of (1) takes a useful form. Write the dual column as $(sI-A)^t U$. Then
\[
 (sI-A)^t U'=-K^t U . \tag{2}
\]
The gauge is single valued and invertible on the punctured disk. At $z=s-\lambda$ the residue of (2) is $R=-P^t K^t$. We have $R^2=-rR$ and $\operatorname{rank}R=q$. Its exponents are $-r$ on $\operatorname{im}P^t$ and zero on $\ker R$.

There is **no meromorphic solution of (2) with a pole** here. Indeed, otherwise
\[
 B(t)=\operatorname{Res}_{s=\lambda} e^{st}U(s)\,ds
\]
is a nonzero $e^{\lambda t}$ times a polynomial vector, since each pole coefficient gives a different degree. Under this residue $s$ acts as $\partial_t$ and $\partial_s$ as $-t$. Consequently
\[
 t B'=t A^t B+(K^t-I)B .
\]
The column $t B(t)$ satisfies the dual Bessel equation after the substitution $t\mapsto-t$, impossible by §2.

For clarity, write (2) as $zU'=(R+\sum_{j\ge1}R_j z^j)U$. There are $D-q$ independent holomorphic solutions with arbitrary initial vectors in $\ker R$ since $hI-R$ is invertible for positive integers $h$. For each $u_0\in\operatorname{im}P^t$ start a further solution
\[
 U=z^{-r}\sum_{h\ge0}u_h z^h+(\log z)V(z)
\]
with $V$ a holomorphic solution of (2). Until $h=r$ solve using the invertible $(h-r)I-R$, starting at $h=1$. At $h=r$ the obstruction is the projection $I+R/r$ to $\ker R$ along $\operatorname{im}P^t$ of $\sum_{j=1}^r R_j u_{r-j}$. Choose $V(0)$ equal to that projection. The derivative of $\log z$ subtracts exactly this term on the right in the coefficient recursion. Set the free kernel component of $u_r$ to zero, then solve successively with invertible matrices. These expansions converge. For example on a smaller disk of radius $a$, the weighted sum $\sum_{j\ge1}\|R_j\|a^j$ is finite and the inverses are $O(1/h)$. First bound the weighted holomorphic coefficients by taking a maximum over preceding indices and absorbing the factor for large $h$. The same estimate then applies to the forced recursion since $V$ is holomorphic.

The linear obstruction map $u_0\mapsto V(0)$ is injective by the pole exclusion. Otherwise a nonzero kernel vector would produce a meromorphic solution with leading term $z^{-r}u_0$. Thus variation in (2) is square zero of rank $q$. Taking the inverse transpose and undoing a single-valued gauge gives the same for (1).

## 4. A lost logarithm would give a primal exponential

All columns of (1) have the form $C(z)+(\log z)J(z)$ with meromorphic $C,J$. To see this directly, (2) has a fundamental matrix $L(z)(I+N\log z)$ by the construction in §3, with $L$ meromorphic and $N^2=0$ constant. Its inverse transpose has the same form with the appropriate constant matrix and a meromorphic prefactor. Gauge back to (1). The residue of (1) is $R_0=P(K-I)$, with $R_0^2=(r-1)R_0$. There are no negative integral eigenvalues, so $C,J$ are holomorphic. Indeed at a negative lowest power the log coefficient first and then the constant coefficient would be killed by an invertible indicial matrix. The constant term gives
\[
 J(0)=R_0 C(0)\in\operatorname{im}P .
\]
For $r>1$ the log equation gives $R_0J(0)=0$, so in fact $J(0)=0$ since $R_0$ acts by $r-1$ on $\operatorname{im}P$. At $r=1$ the residue can be nilpotent and we use the full inclusion. Every column in the image of variation therefore has value in $\ker(\lambda I-A)$ at $\lambda$.

No nonzero polynomial solution of (1) has that property. To prove this, write such a column as $W(s)=\sum_{j\ge0} c_j(s-\lambda)^j$, a finite sum. Its equation gives
\[
 (j+1)(\lambda I-A)c_{j+1}=(K-(j+1)I)c_j .
\]
In particular $(K-(m+1)I)c_m=0$ at the top degree $m$. With $d_j=(-1)^j j!c_j$, this reads $(A-\lambda I)d_{j+1}=(K-(j+1)I)d_j$. Together with $(A-\lambda I)d_0=0$ it says exactly that
\[
 Y(t)=e^{\lambda t}\sum_{j\ge0} d_j t^{-j-1}
\]
solves the primal Bessel equation, contradicting §2.

The variation image in (1) thus meets the entire polynomial space trivially. Projection to the scalar equation loses no rank, and its variation still squares to zero. This proves §1.

## 5. Checks and Mystery ledger · ej + tt

- At $n=2$ the rank of the scalar equation is two for equal as well as unequal lengths. Each occurring frequency has one occupation. Thus even the collision of the two labelled zero-frequency signs for equal lengths gives a single unipotent block. With unequal positive lengths there are four finite points, all with the same block size.
- At $(1,2,3,4)$ the two balanced occupations select $(1,4)$ and $(2,3)$. Here $D=16,b=6$. At zero there are two blocks of size two and six of size one.
- For even $n$ the rank count forces $2q_\lambda\le D-b$ at every finite point. The two obstructions are different. A missing logarithm would produce a pole of a dual meromorphic solution. A logarithm invisible after projection would produce a polynomial primal column with a prescribed value. Both give a forbidden isolated exponential.
- With odd C1450 and even §1, the whole occupation function is visible from finite local variation ranks. No varying spectral parameter or global monodromy group is needed for this conclusion. At repeated lengths it recovers occupation counts, which need not be counts of labelled subsets. Section 6 settles the corresponding inverse question. A fresh cold reader verified §§1–4 including the exceptional cases. This is an internal proof review, without a priority judgment.

## 6. What uniquely identifies the lengths?

**Finite local classes can agree for exponentially many different inputs.** Consider the two lists $(a,2a,2a)$ and $(a,a,3a)$. Both have total $5a$ and the same unordered multiplicities. With $x$ recording selected mass in units of $a$, the occupation polynomials are
\[
 (1+x)(1+x^2+x^4)=(1+x+x^2)(1+x^3)=1+x+\cdots+x^5 .
\]
Take $m$ independent choices of these lists at scales $a=6^j$, $0\le j<m$. The different scales have disjoint possible lengths. There are $2^m$ distinct length multisets, each with $n=3m$, $D=6^m$, the same $b$ and all the same $q_\lambda$. Indeed the occupancy polynomial enumerates all integers between zero and $6^m-1$ once by base six. If desired divide by the common total. All these inputs give the same conjugacy class **separately** at each finite point by §1. This says nothing about simultaneous conjugacy of the full representations. The phasor recurrence width and its forced leading polynomial agree as well. The weighted skewness widths and characteristic orders also agree after normalization by C1452. For pairwise distinct lengths, in contrast, occupation counts already count all labelled subsets and determine the lengths by the elementary inversion below with $i$ replaced by one.

**Adding just the baseline coefficients suffices, without higher corrections.** Suppose $n$ is known. For the projected phasor characteristic function take the coefficients of $e^{i\lambda t}t^{-n/2}$, including the outer endpoint at total length $L$. Regard them as a finitely supported function of $\lambda$, assigning zero at every missing frequency. Divide by the nonzero coefficient at $L$ and reindex by selected mass $p=(L-\lambda)/2$. The resulting function is the coefficient function of the finite formal product
\[
 \prod_{i_0=1}^n(1+i\,x^{w_{i_0}}).
\]
Indeed a selected sign changes one quadratic phase by $i$ and all determinant magnitudes are the same. Exponents may be arbitrary nonnegative real numbers, with $x^a x^b=x^{a+b}$.

For the normalized whitened sphere the same data can be read at the **interior** heights by C1452 §4. At the height for mass $p$ divide the coefficient of $e^{ih(\lambda)t}t^{-(n-2)/2}$ by
\[
 \frac{(2\pi)^{(n-2)/2} e^{-i\pi n/4}}{|S^{n-2}|\,(6/\sqrt{1-\lambda^2})^{(n-2)/2}},\qquad \lambda=1-2p .
\]
The signature is $2l-n$ for a choice of $l$ indices. Thus the coefficients are again precisely those of the product at $0<p<1$. Adjoin the known endpoint coefficients $1$ and $i^n$ at masses zero and one.

The smallest strictly positive exponent of the product is the smallest length $a$, and its coefficient is $i$ times its multiplicity $m$. Remove $(1+i x^a)^m$ by exact coefficient division, and repeat. Division up to the known total length uses only finitely many powers of $x^a$ even for incommensurable exponents. This identifies the full multiset. Cancellations at large masses are harmless since each step concerns the smallest remaining length. The same argument applies to the ordinary labelled subset product with phase one. The inverse problem here assumes exact spectral coefficients, with no efficiency or noise guarantee.

These two statements settle the last inverse question in §5 for arbitrary repeated lengths. Finite local classes alone can lose the grouping of the steps. The leading physical coefficients alone recover it even when some leading terms vanish.
