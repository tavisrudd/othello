# C1451 · Hard global invariants, attainable near equal weights

12 December 2026 · Private research. Uses the reductions in the supplied `algorithmic_research_packet` §§1, 5.1 and 5.4, the width and non-cancellation proofs in C1449 and the odd scalar theorem in C1450. The all-parity and unrestricted extensions now use the separate proofs in C1454 and C1452. New here relative to that packet are distinct quarter-target padding, the near-equal odd family, exact membership of width as a counting function and a single separation statement. No priority claim.

## 1. Inputs, observables and results

The input is a binary list of positive rational weights summing to one. Use $n\ge3$. Define $\delta=\max_i|nw_i-1|$. Write
\[
 X=\sum w_i\cos\theta_i,\quad H=\left|\sum w_ie^{i\theta_i}\right|^2,\quad
 T=\sum x_i^3/\sqrt{w_i},
\]
with independent uniform phases and with $x$ uniform on the unit sphere of $(\sqrt w)^\perp$ for the last observable. This is the whitened sphere convention of C1445. Smoothness means existence of a smooth local density representative. Use the fixed positive targets
\[
 H=1/4,\qquad X=1/2,\qquad T=2/\sqrt3 .
\]
Let $r$ denote the minimum shift span of an eventual nonzero recurrence over $\mathbb C[m]$ for $\mathbb E H^m$. With distinct weights $a_j$ of multiplicities $n_j$, put $D=\prod(n_j+1)$ and $q_0=\#\{k:0\le k_j\le n_j,\ \sum_j(n_j-2k_j)a_j=0\}$. The scalar Cauchy transform is $G(s)=\mathbb E[(s-X)^{-1}]$. A missing singularity has identity local monodromy, even at an apparent pole.

| Function or decision | Complexity | Restriction already sufficient | Proof input |
|---|---|---|---|
| Singular density at the target for $H$ or $X$ | NP-complete | distinct, $n=4m$, $\delta<2^{-n}$ | local calculation below, C1449 for unrestricted membership |
| Singular density for $T$ | NP-complete | distinct, $n=4m$, $\delta<2^{-n}$ | local calculation for hardness, C1452 §§4, 8 for unrestricted membership |
| Normalized leading coefficient for each density | #P-complete on the restriction, parsimoniously | same | §2 |
| $q_0/2=2^{n-1}-r$ for distinct weights | #P-complete, parsimoniously | distinct, even $n$, $\delta<2^{-n}$ | C1449 for width interpretation |
| $r<2^{n-1}$ | NP-complete | same | C1449 |
| $r$ itself | in #P, #P-complete under a single query and polynomial-time postprocessing | same | C1449 |
| Multiplicity of $-1$ in scalar local monodromy at $s=1/2$ | #P-complete, parsimoniously, on odd $n$ | distinct, $n=4m+1$, $\delta<4/(3n)$ | C1450 |
| Rank of local variation $M_{1/2}-I$ | #P-complete, parsimoniously | distinct, $n=4m$, $\delta<2^{-n}$ | C1450, C1454 |
| Nonidentity of the same local monodromy | NP-complete | same | C1450, C1454 |

The first three and last two rows also hold on the indicated odd restriction. All restricted domains are polynomial-time recognizable. One may extend each restricted function by zero on malformed inputs. No hardness of a global monodromy group or noisy numerical measurement follows. The recurrence and Cauchy equations are specified only by the weights. The size of an expanded equation plays no role in the reductions.

## 2. The leading coefficient is an integer count after normalization

Write $N$ for the number of labelled subsets with weight $1/4$. For $n=4m$ or $4m+1$ and $\delta<4/(3n)$ any such subset has exactly $m$ members. Indeed a subset of size $k$ has $n$ times its mass between $k(1-\delta)$ and $k(1+\delta)$. Already $(m+1)(1-\delta)>n/4$ and $(m-1)(1+\delta)<n/4$. These inequalities hold even for $m=1$.

Let $Y$ be one of the observables, $v$ its target, $d$ the dimension of its smooth parameter space and $\chi$ a smooth cutoff equal to one near $v$ and supported in a small interval avoiding all other critical values. Use $\exp(itY)$ with $t\to+\infty$. The coefficient of $e^{itv}t^{-d/2}$ in $\mathbb E[\chi(Y)e^{itY}]$ is
\[
 C_Y=N\frac{(2\pi)^{d/2}}{V\,|\det B|^{1/2}}\,e^{i\pi\sigma/4},
\]
where the table gives the volume normalization, Hessian determinant and signature difference per point. Take $s=1-2p=1/2$ at $p=1/4$.

| $Y$ | $d$ | $V$ | $|\det B|$ | $\sigma$ |
|---|---:|---|---|---:|
| $X$ | $n$ | $(2\pi)^n$ | $\prod w_i$ | $2m-n$ |
| $H$ | $n-1$ | $(2\pi)^{n-1}$ | $(2s)^{n-1}(\prod w_i)/s$ | $2m-n+1$ |
| $T$ | $n-2$ | $\operatorname{vol}(S^{n-2})$ | $(4\sqrt3)^{n-2}$ | $2m-n$ |

For $X$, every angle is zero or $\pi$ at a critical point. The negative signs make the subset. The Hessian is diagonal with entries $-\sigma_iw_i$.

For $H>0$ every phasor must be parallel or antiparallel to the resultant. Remove the common rotation by fixing the last angle. Equivalently orient the resultant positively and use the subset of opposite directions. There is exactly one point of the quotient per such subset. Put $v_i=\sigma_i w_i$ with $\sum v_i=s>0$. The quadratic Hessian matrix is $2(vv^t-s\operatorname{diag}v)$. The line of constant vectors is its kernel. On $v^t x=0$ the remaining form is the restriction of $-2s\operatorname{diag}v$. This cuts out one negative direction since the constant vector has negative square for the latter form. Thus its inertia is $(m,n-1-m)$. The matrix determinant lemma on deleting the last row and column gives the rank-one correction $1-\sum_{i<n} v_i/s=v_n/s$, proving the absolute determinant. The difference angles are independent uniform by translation of Haar measure.

For $T$ the Lagrange equation after division by $3\sqrt{w_i}$ is $u_i^2=T u_i+1$ for $u_i=x_i/\sqrt{w_i}$, by the two constraints. The upper cluster with mass $p$ has level $\sqrt{(1-p)/p}$ and the other $-\sqrt{p/(1-p)}$. The value $(1-2p)/\sqrt{p(1-p)}$ is strictly decreasing and equals the stated target at $p=1/4$. The tangent space splits into internal zero-mean spaces of dimensions $m-1$ and $n-m-1$. The constrained Hessian is the restriction of $\operatorname{diag}(6u_i-3T)$, giving $\pm3/\sqrt{p(1-p)}=\pm4\sqrt3$ on these two spaces.

The coefficient formula now follows from the ordinary nondegenerate stationary phase formula, or directly from the Morse normal form. In quadratic coordinates the density at the origin picks up $1/\sqrt{|\det B|}$. The Fourier transform of the cutoff amplitude is integrable with all polynomial moments. Completing the square against it and using the one-dimensional Fresnel integral in each coordinate gives the stated constant and an error smaller by a factor $t^{-1}$. Away from the finitely many relevant points, integration by parts in a direction differentiating the phase gives rapid decay. If $N=0$, compactness and submersion charts give smooth density near the target. If $N>0$, every contribution has the same phase, so rapid decay is impossible even with an arbitrarily small cutoff. This proves the equivalence for all three densities on the stated restrictions.

The exact integer output is $C_Y$ divided by the entire known nonzero factor multiplying $N$. It is defined as that count, with no encoding of transcendental numbers or rounding convention required. In unrestricted instances different sizes may cancel at this order. C1449 §§3–6 rule out cancellation to all orders for the phasor frequencies, so exact positive-target detection for $H,X$ has subset certificates even without proximity or distinctness. The independent Airy argument of C1452 §§4, 8 gives the corresponding certificate for $T$. For clarity, C1451's elementary local calculation on its own proves the skewness equivalence only under a size restriction.

## 3. A counting source and the tags

Use labelled positive-integer SUBSET SUM with $m\ge1$, sum $A$, target $0\le T_0\le A$ and solution count $N_0$. For completeness its counting hardness follows directly from Boolean witness verification. For a fixed input, unroll a polynomial-time deterministic witness checker into a polynomial-size circuit on the polynomially many witness bits using local configuration updates. Enforce each gate truth table by clauses on its inputs and output, with fan-in two, and require the accepting output. Each satisfying witness has a unique extension. In base ten give each variable a digit with target one and each clause a digit with target four. Each of the two choices for a variable contributes one in its variable digit and the number of occurrences it satisfies in each clause. Add two separate slack entries per clause contributing one and two. All digits remain below ten even for arbitrary subcollections. Each satisfied clause with one to three occurrences true has exactly one way to fill the deficit, and an unsatisfied clause has none. This is a parsimonious construction. Trivial cases can be handled directly with fixed zero- or one-solution examples. Membership follows by guessing the labelled subset.

Write $u_i$ for the inputs. For $1\le i\le m$, use
\[
 b_{i,0}=L3^i,\quad b_{i,1}=L3^i+u_i,\quad
 U=L\sum_i3^i+T_0,\quad S=\sum b_{i,j}.
\]
Here $L>A$. The tags are all distinct. Low digits total less than $L$. In base three above the low part every digit is zero, one or two. Thus subsets at $U$ choose precisely one entry per pair and encode solutions bijectively, even if the original inputs repeat. All integers have bit lengths polynomial in the input.

## 4. A quarter with distinct entries

**Packet check.** With $c=4U-S=2L\sum_i3^i+4T_0-A$ one has $c>U$ and $c-\max b_{i,j}\ge L3^m-2A>0$. Appending $c$ gives an odd, distinct instance. Filling instead to $4m$ entries with zeros and adding the same $B>4U$ to all entries forces cardinality $m$ at one quarter of the new total. All $m$ slots are needed by tags. This gives positive near-equal weights, with repeated padding when $m>1$.

**Distinct even version.** Let $p_j=A+j$ for $j=1,\ldots,2m-1$ and choose $L=1+A+\sum p_j$. Append these small pads and $c'=4U-S-\sum p_j$. The last pad exceeds $U$ and every tag by the same inequalities with the extra low sum absorbed in $L$. A small pad alone exceeds the entire required low part, and all low parts together still cannot carry. Thus the same bijection holds and all $4m$ entries are distinct. Add $B>4U$ to every entry and divide by the total. A quarter has size $m$ and residual sum $U$ as before. The relative perturbation is at most $4U/B$, so choosing $B>4U\,2^n$ gives $\delta<2^{-n}$. One may likewise impose any polynomial number of precision bits.

**Distinct odd version.** For $n=4m+1$ the integer obstruction to near uniformity is real. A quarter subset of size $m$ forces $\delta\ge1/(4m)$. We can approach this threshold as closely as desired. Use $2m$ entries $B+b_{i,j}$ and $2m+1$ entries $B-D_l$, with
\[
 \sum_l D_l=B+S-4U,\qquad
 |D_l-B/(2m+1)|\le C,\qquad C=S+4U+n^2 .
\]
For instance divide the specified sum by $2m+1$ with quotient $q$ and remainder $r'$. Start with $q+l$ for $-m\le l\le m$ and add one to the largest $r'$ values. These are distinct. Take $B\ge100n^2C$. All entries are positive. Their sum is $4mB+4U$, so the target is $mB+U$. A smaller subset cannot reach the target since $S<B$. A subset of size at least $m+1$ exceeds it since
\[
 (m+1)(B-\max D_l)-mB\ge \frac{mB}{2m+1}-(m+1)C>U .
\]
Any size-$m$ subset using a pad falls short since $\min D_l>S$. The tags give exactly the desired $N_0$ solutions.

After division by the total, the relative deviations $nw_i-1$ differ by at most $4C/B$ from $1/(4m)$ for tags and $-1/(4m+2)$ for pads. Indeed their numerators before normalization differ from the corresponding limiting ones by at most $C$ in the raw weights, and the denominator after scaling by $4mB$ differs from one by $U/(mB)$. The strict slack is $4/(3n)-1/(4m)=(4m-3)/(12mn)>1/(25n^2)\ge4C/B$, giving the required $\delta<4/(3n)$. Taking $B$ still larger gives any prescribed positive additive tolerance above the bound $1/(4m)$. For arbitrary subset size the minimum of $|n/(4k)-1|$ over integers $1\le k\le n$ is $1/(4m)$ for $n=4m+1$, by testing the two nearest integers $m,m+1$. Thus this is also the sharp infimum for **any** quarter witness. At equality the maximizing entries must all agree for a size-$m$ witness. For $m=1$ equality can occur with distinct weights.

For these odd, distinct instances C1450 identifies the count at the fixed point $1/2$ with the entire multiplicity of $-1$ in the minimal scalar equation. For arbitrary positive weights and odd $n$, guessing the occupation counts in fixed-length binary blocks without duplicate encodings shows membership in #P. The eigenvalues are then all $\pm1$ and the local action is semisimple, proving the odd decision statement as well. By C1454 the rank of variation in the even case is exactly the same occupation count, now the number of unipotent blocks of size two. Thus both exact rank and nonidentity have the same simple membership tests across all sizes. The even distinct construction gives parsimonious hardness arbitrarily near uniform weights. These are local invariants of the minimal scalar equation.

## 5. A balanced split and the complexity of width

Complement the source target first if necessary to arrange $2T_0\ge A$. For the tags let $c=2U-S=2T_0-A$. If $c>0$, appending $c$ gives $2N_0$ balanced subsets, paired by complements. Those omitting $c$ have target $U$ and those containing it require $S-U$ among the tags. If $c=0$, omit the padding and the number of balanced subsets is $N_0$, already even by complementation. This is why the original reduction of the deficit can require a factor two.

For a parsimonious reduction **to the deficit**, before tagging append one extra source entry $A+1$ and increase the original target by $A+1$. It must be selected. With the updated values, $2T_0-A>0$ automatically, even at either original endpoint. Tag this new list. Append two distinct entries $V,V+c$ with $V>S$. The half total is $U+V$. Exactly one large entry is selected. Selecting $V$ asks for $U$ and selecting $V+c$ asks for $S-U$. All balanced subsets have exactly half the cardinality by the one-per-pair condition and complementation. They total $2N_0$. All entries are distinct. Adding a common integer larger than the residual total forces half cardinality and preserves the solutions. As before one may take the common offset large enough for $\delta<2^{-n}$ with polynomial bit length.

By C1449 the deficit $2^{n-1}-r=q_0/2$ on distinct weights therefore counts the original witnesses exactly. It is in #P by fixing the first sign positive and guessing the remaining signs. Positivity of the deficit is NP-complete. More generally for repeated lengths $r$ itself is a #P function by guessing one occupation vector with positive signed sum. The reduction computing $N_0=2^{n-1}-r$ needs a single answer followed by polynomial-time subtraction. It is **not** parsimonious to raw width, which is always positive for a valid input. This impossibility concerns reductions producing valid inputs. A parsimonious reduction exploiting malformed zero outputs instead would decide satisfiability by testing validity, hence imply P = NP. The decision test $r<2^{n-1}$ for unrestricted instances is automatic with any repeated length since $D<2^n$, and otherwise equivalent to a balanced split.

By C1452 the skewness width $r_T=r-1$ on **every** normalized input here. Count strictly positive occupation sums smaller than one to see directly that $r_T$ is in #P. Its maximum on distinct inputs is $2^{n-1}-1$ (choose superincreasing entries), so the deficit, decision and one-query reductions are identical with this shifted threshold. The unrestricted fixed-target result does not make the unrestricted leading coefficient a positive count.

## 6. What this separates

On distinct rational weights the order of the projected characteristic function is $2^n$ and that of the scalar Cauchy transform is $2^n-\binom n{\lfloor n/2\rfloor}$. Both integers are easy to write in binary. At odd $n$, even fixing that second order and a rational point independently of the encoded subset data at a given size, a single local multiplicity carries the count. At even $n$ one integer, the recurrence width, does the same after subtraction. The algebraic order, the number of singular locations and the minimum width therefore measure different information.

The moments themselves have an independent elementary polynomial-time oracle. For rational phasor lengths $b_i/B$, compute the scaled moments $B^{2m}M_m$ by adding one step at a time. The update is a convolution with factors $\binom{m}{j}^2 b_i^{2j}$ against earlier scaled moments at $m-j$, by averaging the new angle. Each intermediate scaled moment is at most $B^{2m}$. This gives polynomial bit cost in the input size and the requested prefix length. Faster implementations and adjoints are separate from the hardness result. The integer subset counts also admit the usual pseudo-polynomial dynamic programming over total integer mass. No strong NP-hardness is asserted.

## 7. Mystery ledger · ej + tt

- Settled in the reductions. Repeated zero padding is unnecessary. The hardness survives pairwise distinct weights and exponentially small perturbation for the even quarter and balanced targets.
- Settled in the odd family. A quarter cannot occur arbitrarily close to the uniform point at fixed odd size. The reduction reaches the sharp infimum plus arbitrary slack. This explains why merely adding a common offset cannot handle the odd monodromy target.
- Settled. The number of positive occupations makes width itself a counting function. Width and its deficit have different reduction types. No global group invariant is inferred from the local result.
- The independent enumeration in `enumeration/` at 87fc6f09a reproduced 244 source cases and seven constructions. Two exhaustive oracles visited 3,130,144 subsets each. The recorded maximum of $n\delta$ for the new odd family is $261275/209012<4/3$. The finite tests use a fixed offset and do not establish arbitrary precision. Independent cold review accepted the proof with minor clarifications now incorporated. The subsequent unrestricted skewness and even scalar conclusions use the separate cold-reviewed C1452 and C1454 proofs. The bounded comparison in `2026-12-12-hardness-audit.md` leaves the unequal-step source open. No priority verdict.
