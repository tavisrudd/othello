# C1439 · A five-mode unitary rigidity theorem and the oscillator quartic

11 December 2026 · Research proof prompted by Neon's conference matrix observation. All arguments here are by hand. No priority judgment. The inputs from this card are `2026-12-11-c1439-five-hafnians.md` (HF) and `2026-12-11-c1439-conference-segre.md` (CS).

## 1. Rigidity without assuming flatness or suppression

Let $\zeta=e^{2\pi i/3}$ and mark a pentagon on five modes. Put $M_{ii}=0$, $M_{ij}=1$ on the edges and $M_{ij}=\zeta$ on the diagonals of the pentagon. For two distinct rows the three common nonzero positions contribute $1,\zeta,\bar\zeta$ to their Hermitian product. Thus $MM^*=4I$. Any four vertices induce a path of length three, and the three matching products again give $1,\zeta,\zeta^2$. All five principal four-Hafnians vanish.

**Theorem.** Every complex symmetric unitary $U$ of order five with zero diagonal is $M/2$ up to simultaneous permutation and diagonal unitary congruence $U\mapsto DUD$. In particular flatness off the diagonal and vanishing of all five principal four-Hafnians are automatic.

**Support.** In the support graph two vertices cannot have exactly one common neighbor, by row orthogonality. Degree zero is impossible. Degree one splits off a two-vertex block, leaving a hollow symmetric unitary of order three, impossible by the same common-neighbor condition and absence of isolated vertices. If $v$ has degree two with neighbors $a,b$, then $a,b$ cannot be adjacent and every other vertex is adjacent either to both or to neither. Minimum degree two forces both remaining vertices to be adjacent to both. They cannot be adjacent to each other, since then either one and $a$ have just one common neighbor. The resulting $K_{2,3}$ support forces singularity. Thus minimum degree is three, and some vertex has degree four by parity.

**Orthogonality.** Rephase the full row to $(0,r_1,r_2,r_3,r_4)$ with $r_i>0$. For the remaining symmetric block $B$ put $C_{ij}=r_i B_{ij}r_j$ and $x_i=r_i^2$. Since $Br=0$, $C$ has zero row sums. Solving those four equations gives
\[
 C_{12}=C_{34}=A,\qquad C_{13}=C_{24}=B',\qquad
 C_{14}=C_{23}=C',\qquad A+B'+C'=0 .
\]
Orthogonality of the first two rows in the remaining block, retaining their leading entries, reads
\[
 x_1x_2+B'\overline{C'}/x_3+C'\overline{B'}/x_4=0 .
\]
All permutations give the corresponding equations. No matching weight can vanish, by taking a pair whose two cross terms use that weight. They cannot all be real multiples of one complex number, since two would have the same sign after common rotation, contradicting positivity of the equation with that cross pair. By the zero sum, no two are real multiples. Imaginary parts now force every complementary pair of $x_i$ equal. Hence $x_i=1/4$. Real parts give the same pairwise real inner products for $A,B',C'$. Taking the inner product of each with their zero sum gives equal lengths. The three phases differ by thirds of a turn. Row norms give $|B_{ij}|=1/2$ off the diagonal. The permutation group on the four indices permutes the three matchings arbitrarily, and a common phase on the block is free by rephasing the leading mode inversely. This leaves exactly one class, represented by the exhibited matrix.

This unitarity argument uses no Hafnian condition. Conversely, for the all-odd tangent cone HF gives **two** nonzero-edge complex diagonal-scaling orbits dense in their respective toric components before relabelling. Inside either orbit write $x_{ij}=d_i d_j M_{ij}$, or use the conjugate pattern. Orthogonality reduces to a positive combination of the three cube roots summing to zero. Thus the three $|d_k|^2$ for each complementary triple are equal, giving flatness. The two unitary classes modulo phases alone interchange under an odd relabelling. Neither the split quadrics nor the star boundary can contain an invertible hollow matrix. The cone still has seven irreducible components. No analytic normalization of the five-cusp locus follows from this argument.

## 2. A sharp cutoff and a photon-count law

**Cutoff.** For any order $n>5$ no invertible hollow symmetric complex matrix can have all principal four-Hafnians zero. Pick an edge $h=x_{12}\ne0$ and set $(a_i,b_i)=(x_{1i},x_{2i})$ on the remaining vertices. As in HF,
\[
 x_{ij}=-(a_i b_j+a_j b_i)/h .
\]
A zero column pair gives an isolated vertex. If $a_i=0$ but $b_i\ne0$, on every triple $i,j,k$ the two HF equations give $a_j a_k=0$ and $a_j b_k+a_k b_j=0$. Thus all $a_j=0$, giving a star, and similarly for the other row. Otherwise every triple of ratios $a_i/b_i$ sums to zero. With four or more ratios subtracting two such sums forces all ratios equal, impossible over $\mathbf C$. Order five is sharp.

In the pure undisplaced equal-squeezing model the symmetric pairing matrix is $\lambda U$, $0<\lambda=\tanh r<1$. Here $U=TT^t$ with $T$ the interferometer. Every symmetric unitary has such a factorization. Zero diagonal means no same-mode pair amplitude in this basis. For a number pattern $n$ the amplitude is proportional to
\[
 \sqrt{\prod n_i!}\ [z^n]\exp(\lambda z^t U z/2).
\]
The four-distinct-mode amplitudes are $\lambda^2$ times the corresponding Hafnians up to the common vacuum factor. Consequently every such pattern is dark at order five. Events involving repeated modes are essential.

| Pattern at total photon number four | Number | Squared amplitude per pattern, removing vacuum probability and $\lambda^4$ | Conditional mass |
|---|---:|---:|---:|
| $2+2$ | 10 | $\lvert U_{ij}\rvert^4=1/16$ | $1/7$ |
| $2+1+1$ | 30 | $2\lvert U_{ij}U_{ik}\rvert^2=1/8$ | $6/7$ |
| $1+1+1+1$ | 5 | 0 | 0 |
| $4$ or $3+1$ | 25 | 0 | 0 |

The total reduced weight is $35/8$. This is also the coefficient of $\lambda^4$ in $(1-\lambda^2)^{-5/2}$. Suppression on distinct modes alone would not identify the state among arbitrary nonhollow matrices. For example diagonal unitaries satisfy that suppression trivially. Nor does the theorem identify the interferometer, which admits right real orthogonal freedom.

## 3. A direct bridge to the local oscillator energy

Fix one junction. The six signed pentagon axes here belong to the negative eigenspace. They are distinct from the six binary ground-state axes in the positive eigenspace. No canonical pairing between those two six-sets is required. Let $P$ be the orthogonal projection of edge weights onto the zero-row-sum space, and $Q(u)=3\|Pb(u)\|^2=-\frac52(\sum u_i^4-\frac{13}{20}\|u\|^4)$ on centered real inputs.

Use the six even translates $T_j$ of a signed pentagon in CS §3, each with positive signs on cycle edges. Form six matrices $M_j$ in the **same phase convention**, using $1$ on positive edges and $\zeta$ elsewhere off the diagonal. Define the quadratic amplitude $A_j(u)=u^t(M_j/2)u$ and let $\bar A$ here denote the average over the six choices. For real $u\in\mathbf1^\perp$ and $b(u)_{ik}=u_i u_k$ with $i<k$,
\[
 A_j=\frac{1+\zeta}{2}\sum_{i<k}u_i u_k+
       \frac{1-\zeta}{2}\langle T_j,b(u)\rangle .
\]
CS gives $\sum T_j=0$, $\sum T_jT_j^t=12P$ and $Q=3\|P b(u)\|^2$. Hence
\[
 \boxed{\sum_{j=1}^6 |A_j-\bar A|^2=3Q(u)},\qquad
 \sum_{j=1}^6 |A_j|^2=3Q(u)+\tfrac38\|u\|^4.
\]
Thus the quartic energy of `conference-noise-metastability` is **twice the population variance** of these coherently gauged quadratic amplitudes. Even the second formula, involving intensities only, recovers the energy for fixed known real input. This relates the five-mode and six-state constructions literally without proposing an optical implementation of a stochastic process. The five soft projective directions are exactly the real centered inputs on which all six amplitudes agree.

## Evidence boundary and mystery ledger

Zero external works read in full for this note. [Et-Taoui v1](https://arxiv.org/pdf/1409.4282v1), partial, order-five discussion and Theorems 2 and 4, cache `arXiv:1409.4282` SHA-256 `835b1bf8107429260d6d2b66c1970a458b8793e41b661ad5e98a4d6cde692da2`. The matrix itself is already the $q=5$ case of that character construction up to an overall phase. [Hamilton et al. v2](https://arxiv.org/pdf/1612.01199v2), partial, (6), (10)–(11) and the equal-squeezing discussion, cache `arXiv:1612.01199` SHA-256 `abe8eff307130b0368780e84f8cb7eab5c5422c219778700c08da0780bd70f3d`. The repeated-mode calculation here uses the exponential directly.

An independent cold reader checked all three sections and recommended clarifying the distinction between the two six-sets, incorporated above. The ej + tt pass removed flatness and then suppression from the hypotheses, gave a sharp dimension cutoff for the simultaneous equations and identified the exact amplitude variance. These points are settled by the calculations above. No further hypothesis is needed for the five-mode matrix classification. The analytic five-factor normalization question remains as in HF. No claim of a new conference matrix, new optical platform, or precedence for the converse theorem.
