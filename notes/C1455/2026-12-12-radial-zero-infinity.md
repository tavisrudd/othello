# C1455 · The two remaining local classes of the radial equation

12 December 2026 · Private research. Use the notation and proofs of `2026-12-12-radial-order.md`, called RO. C1450 and C1454 give the projected Cauchy classes and polynomial kernel. This note identifies the **full** local Jordan partitions at zero and infinity. No claim about simultaneous conjugacy.

## 1. Formulas

For $n\ge2$ write $q=q_0$, $d=D-b-c$, $R=D-b$ and $J_j(\zeta)$ for a block of size $j$ with eigenvalue $\zeta$. At infinity the order-$d$ radial equation is regular singular and unipotent. For
$0\le k\le\lfloor(n-2)/2\rfloor$, the number of blocks of size $n-1-2k$ is
\[
                  [x^k](1-x)B(x).
\]
In particular there is one block of size $n-1$ for any positive lengths. At zero the equation is also regular singular. For **odd** $n$ the complete list is
\[
 \frac q2 J_1(i),\qquad \frac q2 J_1(-i),\qquad
 \frac{D-2b-q}{2}J_2(1).
\]
For **even** $n$, let $\chi=1$ if every length multiplicity $n_j$ is even and $\chi=0$ otherwise, and put $\sigma=(-1)^{n/2-1}$. The complete list is
\[
 \frac{q-\sigma\chi}{2}J_3(1),\qquad
 \frac{q+\sigma\chi}{2}J_1(-1),\qquad
 \left(\frac{D+\sigma\chi}{2}-b-q\right)J_2(1),\qquad
 (b-c)J_1(1).
\]
The two possible signs of $i$ are paired, so dualizing local systems has no effect on any of these tables.

## 2. Imported local transformation rule

**External read scope.** One original source, partial, zero full-text reads. M. Dettweiler and C. Sabbah, *Hodge theory of the middle convolution*, arXiv:1209.4185v4, cached PDF https://arxiv.org/pdf/1209.4185v4, SHA-256 `1a409cb711dcc66186f7350fbc0ee2ba00c9225d0cb9b6325cf365b5d822a991`. See particularly §1.1 around Lemma 1.1.1, Assumption 1.1.2, (1.1.3)–(1.1.5) and Definition 1.1.8 and Remark 1.1.9, and §1.3 around (1.3.5)–(1.3.9) and Proposition 1.3.11. Below we use only the formal stationary phase correspondence of (1.3.5)–(1.3.7) in its regular part at the origin for the block calculation and in its irregular part for the alternative regularity check. No Hodge-number comparison or restriction on scalar monodromy at infinity is needed.

For a minimal extension with regular singularity at a finite point, the list of **vanishing** blocks is obtained from the local monodromy list by shortening each eigenvalue-one block by one and deleting size zero. All other blocks are unchanged. This is the image of the nilpotent logarithm on the unipotent part. The inverse reconstruction (Remark 1.1.9) uses the rank for the remaining simple eigenvalue-one blocks.

For a simple holonomic module and its Fourier transform, the vanishing blocks at zero on one side are the blocks of the **regular formal summand at infinity** on the other. This is the exponential factor zero, with ramification one, pole order zero and no sign correction. In particular, multiplying by a Kummer factor with character $-1$ on the punctured line and taking the simple extension negates the eigenvalues of that regular summand, with all block sizes unchanged. This uses the Fourier transform with kernel $\exp(-ts)$ as in RO, or its inverse up to reflection. Summands with nonzero exponential factor retain that factor under such a regular twist. When applying this comparison below we verify regularity on the finite side. The formal correspondence itself identifies regular summands even before that verification.

Apply this to the module of the moment generating function $\phi(t)=\mathbb E e^{tH}$ from RO §3. Its minimal extension is simple by RO §2, of rank $R\ge2$. Its Fourier transform is the simple radial Cauchy module of rank $d$ by RO §4. At $t=0$ the nilpotent of $\phi$ is $N|_{\operatorname{im}N}$. Its vanishing blocks therefore give exactly $N|_{\operatorname{im} N^2}$, of dimension $d$. This exhausts the entire rank at $s=\infty$, proving regularity there and the asserted block sizes by RO's raising chains. For regularity at all finite points we may use the projective realization in `2026-12-12-projective-certificate.md` and regular singularity of geometric Gauss–Manin systems. There is also a direct comparison avoiding that input, given next.

## 3. A half-power companion

On the positive half-line multiply $\phi(t)$ by $t^{-1/2}$. The rational module remains simple by the invertible scalar twist. In the notation of RO its residue in the meromorphic gauge at zero is $N' - I/2$. Any polynomial differential relation on the open half-line extends to the distribution $t_+^{-1/2}\phi(t)$. Locally expand the analytic factor and differentiate powers by continuation, with no integer exponent and hence no distribution supported only at zero. More explicitly the identity $\partial t_+^\alpha=\alpha t_+^{\alpha-1}$ extends from the integrable range by repeated differentiation away from the negative integer poles. On collecting each nonintegral power all coefficients vanish by the open identity. Conversely any distributional relation restricts to the open identity.

The twisted polynomial row module is the entire Laurent row module. The proof of RO §2 in the gauge now differentiates by the matrices $(h-1/2)I+N'$, invertible at **all** integral degrees. Hence every nonzero submodule contains every Laurent row, by the same local-to-global argument. Its Fourier transform has rank $R$ by the Laurent presentation there (use residue $-K-I/2$). The transformed scalar up to the constant $\sqrt\pi$ is
\[
 G_{1/2}(s)=\mathbb E(s-H)^{-1/2}
           =G_X(\sqrt{s}),\qquad G_X(u)=\mathbb E (u-X)^{-1},
\]
where $X$ is the projected walk. The identity holds on the branch at large positive $s$ by averaging the common rotation at fixed power.

The projected equation descends to the squared variable. In its full system $(uI-A_X)W'=(K_X-I)W$ use the grading sign $J=(-1)^{K_X}$, which anticommutes with $A_X$. The first coordinate is even under $J$, so the monic scalar equation of order $R$ is invariant under reflection after the leading sign is restored. In Euler form with leading coefficient one, uniqueness forces even rational coefficients. Substituting $s=u^2$ thus gives a scalar equation of order $R$ for $G_{1/2}$. The rank calculation proves it is minimal. Its whole solution space is exactly the projected scalar solution space evaluated at $\sqrt s$. In particular it is regular singular at zero, since after the quadratic cover this is the already regular projected system.

For both transform pairs Assumption 1.1.2(1) holds. The modules are simple holonomic, and both sides have strictly positive rank. This excludes both point modules and exponential lines whose transforms are point modules, even if $d=1$.

This gives a second check on regularity of $G$ at zero using (1.3.5)–(1.3.7) of the cited source. An irregular summand there would correspond to a nonzero formal exponential of slope strictly between zero and one at infinity of the $\phi$ system. Such a factor persists under the half-power twist, producing an irregular factor at zero of $G_{1/2}$, which has none. The correspondence for nonzero irregular factors uses the finite-to-infinity map with new ramification $p+q$ and pole order $q$ for old ramification $p$ and pole order $q>0$. There are no point modules intervening since both polynomial modules are simple and have positive rank. Hence to pass from $G_{1/2}$ to $G$ at zero, shorten the unipotent blocks, negate the resulting eigenvalues and reconstruct with rank $d$ as in §2.

## 4. The half-turn

In projected coordinates let $P$ be the spectral projection to $\ker A_X$ and let $r=n/2-1$. If $q=0$ take $P=0$. We have $PK_XP=(n/2)P$ and $JP=PJ$. The full-system residue at the origin is $R_0=P(K_X-I)$ with $R_0^2=rR_0$. The operator
\[
                 \mathcal H W(u)= J W(e^{i\pi}u)
\]
uses positive half-circle continuation and maps solutions to solutions. It implements the loop of $G_{1/2}$ after scalar projection and squares to a full loop of the projected equation.

Write $\chi=0$ also for odd $n$. Then $\operatorname{tr}J=\operatorname{tr}JP=\chi$. In the tensor eigenbasis the sign $J$ exchanges the two eigenvectors of each binary factor and sends every occupation to its complement. Only the all-half occupation can be fixed, and it is balanced with coefficient one in the ordinary symmetric basis. Equivalently $\operatorname{tr}J=B(-1)$. For $r\ne0$ the half-turn trace on the full system is
\[
 \operatorname{tr}(J\exp(i\pi R_0))= e^{i\pi r}\chi .
\]
Indeed along a half-circle of radius tending to zero the evolution tends to the residue evolution, while the operators are conjugate under radial continuation by equivariance. Use $\operatorname{tr}JR_0=r\chi$. The same formula holds at $r=0$ by nilpotence.

On the polynomial kernel of dimension $b$ in C1450 §6 the half-turn is **minus the identity**. The extra level-one constant has this sign. For the residue solutions the meromorphic Bessel column $Y_v$ with $v$ in the kernel of the total logarithm satisfies $Y_v(-t)=JY_v(t)$. Indeed the scalar solutions are even regular functions and an even logarithm-subtracted function plus the even regular solution times $\log t$, by reduction of order. The differentiated row contributes its sign, and the half-logarithm continuation factor acts trivially on $v$. In the residue integral changing $t$ to $-t$ contributes the additional minus from $dt$. Thus the scalar half-turn trace is $e^{i\pi r}\chi+b$.

For odd $n$ the ordinary projected local monodromy is semisimple with $q$ negative signs. On that part the half-turn eigenvalues are $\pm i$ in equal numbers since $J$ on $\operatorname{im}P$ has trace zero. To see the action, the nonintegral exponent solutions start at $u^r$ in $\operatorname{im}P$ and half-turn acts on their leading vectors by $e^{i\pi r}J$. None are lost on projection. The remaining negative signs of the half-turn number $(D-2b-q)/2$, all simple. Applying §3 gives the odd list since $b=c$.

For even $n$ the full turn has square-zero variation of rank $q$ by C1454. Its variation image is identified by taking the coefficient at $u^r$ with $\operatorname{im}P$. Indeed its members are holomorphic, with constant term in $\operatorname{im}P$ by C1454 §4. For $r>0$ that term must vanish. A nonzero holomorphic solution with zero constant must start at the positive eigenvalue $r$, with coefficient in $\operatorname{im}P$. For $r=0$ no nonzero solution can start later. Dimension $q$ gives the identification, which survives projection by the polynomial exclusion. The half-turn acts there by $\sigma J$, so it has $(q\pm\sigma\chi)/2$ size-two blocks with sign $\pm1$. This uses that squaring preserves the sizes of blocks at nonzero eigenvalues. Its total negative multiplicity is $(D-\sigma\chi)/2-b$ by the trace. Subtracting the negative double blocks with their full dimensions leaves $(D+\sigma\chi)/2-b-q$ negative singletons. Shortening the positive blocks, reversing signs and restoring unipotent lengths gives exactly §1, with $b-c$ extra trivial dimensions fixed by rank.

For reference the individual transitions are

| Half-turn block | Radial contribution before the rank correction |
|---|---|
| $J_1(1)$ | none |
| $J_2(1)$ | $J_1(-1)$ |
| $J_1(-1)$ | $J_2(1)$ |
| $J_2(-1)$ | $J_3(1)$ |
| $J_1(\pm i)$ | $J_1(\mp i)$ |

## 5. Checks and consequences

Two steps give $((s-(a+b)^2)(s-(a-b)^2))^{-1/2}$, with trivial behavior at zero for $a\ne b$ and a negative sign when $a=b$. At $(1,1,1,1,2,2)$, $q=3,\chi=1,d=9$. The zero partition has one length-three positive block, two positive length-two blocks and two negative singletons. Infinity has lengths $5,3,1$. The first case checks the nilpotent projected residue and the second requires both half-turn signs. A fresh reader checked these calculations, the source hypotheses including both nonzero ranks, and the full local argument.

For distinct lengths with no balanced occupation, $n\ge3$, the zero monodromy is nonidentity. Indeed there are $D/2-b$ unipotent pairs, positive since the middle binomial probability is strictly below one half for $n\ge3$. At every other finite nonzero signed square the rank is one when there are no collisions, by RO. Every extra nonzero finite pole of the scalar equation is apparent in the strict sense that all local solutions are holomorphic, by projection from RO (2). Hence the primitive polynomial leading coefficient has the threshold product as a divisor and, for these generic parameters, the other finite non-apparent locus consists of zero. For $n=2$ and distinct masses zero is ordinary. These statements do not compute the exponent at zero or the multiplicity of any residual factor at a threshold.
