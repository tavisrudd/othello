# C1452 · Sharp delay at a two-way collision

12 December 2026 · Private research. Companion to `2026-12-12-airy-transfer.md` and C1449 `2026-12-12-oscillatory-rank.md`. No numerical evidence is used.

## 1. Statement

An occupation selects $k_j$ copies from each distinct length with multiplicity $n_j$. Its labelled multiplicity is $\prod_j\binom{n_j}{k_j}$. Its frequency is one minus twice the selected mass. Let $q_\lambda$ count occupations at $\lambda$. At an interior signed frequency $\lambda$ with $q_\lambda=2$, compare the stationary expansions of

- the projected phasor characteristic function at $\lambda$,
- the whitened skewness characteristic function at $h(\lambda)=2\lambda/\sqrt{1-\lambda^2}$.

Lengths are normalized to sum to one. Delay means the number of missing consecutive powers beyond the respective baseline $t^{-n/2}$ or $t^{-(n-2)/2}$, with zero delay when the baseline term survives. Time tends to positive infinity. Negative time is determined by conjugation.

**The two delays are equal.** They are zero unless the two occupations have the same labelled multiplicity and their sizes differ by two modulo four. In that case cancel common choices from their two selected multisets and write $A,B$ for the remaining lengths with multiplicity. Put $N=|A|+|B|$. The common delay is
\[
 \min\left\{j>0\text{ odd}:\ \sum_{a\in A}a^{-j}\ne\sum_{b\in B}b^{-j}\right\}
 \ \le\ N-3 . \tag{1}
\]
Here $N$ is even, and $N\ge4$. Every odd delay $2k+1$, $k\ge0$, occurs with $N=2k+4$, all lengths distinct and algebraic, at a two-way balanced collision. One may instead use a fixed nonzero frequency $\lambda=1/2$ by adding one spectator. In particular no delay bound using only the multiplicity of a frequency is possible, even when that multiplicity is two.

**Positive power transfer.** The same rule compares the positive energy density of the phasor power at $\lambda^2$ when $\lambda>0$. Its localized transform has baseline $t^{-(n-1)/2}$. At an aligned configuration with signed lengths $s_i$ summing to $\lambda>0$, the quadratic term of the power in the angular variations is
$(\sum s_i v_i)^2-\lambda\sum s_i v_i^2$.
The kernel of its matrix consists of constant vectors since every $s_i$ is nonzero. Hence all these points are Morse on the quotient. To pass to the projection integrate also over a uniform common angle. Near $\sqrt H=\lambda$ the phase $\sqrt H\cos\theta$ has a single relevant angle $0$ at projected value $\lambda$. Stationary phase in that angle contributes the nonzero leading multiplier $e^{-i\pi/4}(2\pi t\sqrt H)^{-1/2}$, uniform with derivatives. In a local Morse expansion for $H$ common smooth functions of $H$ preserve the first nonzero order when their value there is nonzero. Indeed multiplication by $H-\lambda^2$ differentiates the demodulated transform and gains a power. Likewise a smooth change to $\sqrt H$ has nonzero derivative there and scales each first surviving coefficient by the corresponding power of the derivative. For a direct proof, change local Morse coordinates so that the new quadratic is the old one times the smooth positive divided difference. The radial coordinate change has a smooth Jacobian depending only on the quadratic value. Its action on the quadratic contractions is triangular with nonzero diagonal, common to all points at that value. The other stationary angle projects to $-\lambda$. Concretely, if the localized transform at positive power starts at
$C_H e^{it\lambda^2}t^{-\alpha}$, $\alpha=(n-1)/2+K$, the corresponding projected term is
\[
 \frac{e^{-i\pi/4}(2\lambda)^\alpha}{\sqrt{2\pi\lambda}}\,
 C_H e^{it\lambda}t^{-\alpha-1/2}.
\]
Here $(2\lambda)^\alpha$ comes from the inverse derivative of the square root. This assertion excludes the power at zero.

## 2. Proof of (1)

Use the scalar equation
\[
 u''+(1+c/x^2)u=0,\qquad c=1/4\text{ or }5/36,
\]
after scaling $x=wt$ for Bessel or $x=w\tau$ for Airy and removing the common power. A normalized wave is $e^{ix}F(x)$, $F=1+O(1/x)$ formally. Put
\[
 (\log F)'=\sum_{j\ge1}\frac{b_j}{(2i)^j x^{j+1}} .
\]
The Riccati equation gives
\[
 b_1=-c,\qquad b_{j+1}=(j+1)b_j-\sum_{p+q=j,\ p,q\ge1} b_p b_q .
\]
Every $b_j$ is strictly negative. The coefficient in $\log F$ is $-b_j/[j(2i)^j]$ at order $j$. For the opposite wave take the complex conjugate. Thus every odd coefficient in the difference of the two formal logarithms is nonzero, and every even coefficient vanishes.

For each labelled assignment the leading modulus is the same at all sign patterns, by the scalar quadratic determinants. At a fixed frequency the phase in both products is proportional to $i^l$ for $l$ selected entries. The selected angle is $\pi$ for the projection, and the selected critical coordinate is $+1$ before centering for Airy. Both give the factor $e^{i\pi/4}$ instead of $e^{-i\pi/4}$. Repetitions multiply each occupation by the product of its binomial counts. Thus the baseline cancels exactly under the stated condition. After division by an invertible amplitude, testing the first unequal coefficient is equivalent to testing the logarithm of the ratio. It is the first odd inverse power sum discrepancy by the recurrence above. The Airy and skewness delays agree by §4 of the companion note.

To bound that discrepancy use
\[
 P(z)=\prod_{a\in A}(1+z/a)\prod_{b\in B}(1-z/b).
\]
The odd part of $\log P$ and the odd part of $P$ start at the same degree since $P(0)=1$. The former has precisely the odd discrepancies divided by their degrees. The coefficient at $N-1$ in $P$ vanishes by equality of the **ordinary** sums. The polynomial cannot be even, since its positive and negative roots have disjoint absolute values after cancellation of common entries. This proves (1).

## 3. Extremizers with only two occupations

For $k=0$ use the singleton $7$ against $1,2,4$. For $k>0$ fix distinct positive rational numbers $a_1,\ldots,a_k$ as specified below. For a small positive rational $e$ use the two lists
\[
 A=\{1/e,ea_1,\ldots,ea_k\},\qquad
 B=\{L/e,eb_1,\ldots,eb_k,1,2\}.
\]
Set $L=1-3e+e^2\sum(a_i-b_i)$ for equality of sums. For $p=1,3,\ldots,2k-1$ solve
\[
 \sum_i(a_i^{-p}-b_i^{-p})= e^p(1+2^{-p})+e^{2p}(L^{-p}-1).
\]
These are precisely the inverse sum equations. At $e=0$ take $b_i=a_i$. The Jacobian in $b$ is the invertible matrix with entries $p a_i^{-p-1}$ by the Vandermonde determinant. There is a real analytic solution for small $e$. At each sufficiently small rational $e$ its entries are algebraic. Clearing the nonvanishing denominators gives a polynomial system over the rationals with nonsingular Jacobian, hence an isolated algebraic point.

With $u_i=a_i^{-2}$ and $d_i=b_i'(0)$ the differentiated equations are
$\sum_i u_i d_i=3/2$ and $\sum_i u_i^l d_i=0$ for $2\le l\le k$. Evaluation at zero by interpolation gives
\[
 d_i=\frac{3}{2u_i}\prod_{j\ne i}\frac{-u_j}{u_i-u_j}
 =\frac32\frac{a_i^{2k}}{\prod_{j\ne i}(a_i^2-a_j^2)}.
\]
Choose the $a_i$ avoiding all nontrivial relations $\sum\eta_i a_i=0$ with $\eta_i\in\{-1,0,1\}$, and every nonempty zero subset sum of the $d_i$. This is possible over positive rationals. Each of the latter rational functions is not identically zero, since letting one included $a_i$ tend to infinity makes its term unbounded and the others tend to zero. There are only finitely many proper closed exclusions. In particular the paired small entries are distinct for sufficiently small $e>0$.

In any balanced sign pattern the two large entries have opposite signs. Choose the orientation giving $1/e$ a plus. Their difference tends to $3$, forcing both $1,2$ to have negative signs. The target remaining small mass on the plus side is exactly $e\sum a_i$. Dividing by $e$ and taking the limit forces the selection of one from each pair by the first exclusion. Any nonempty set of switches would change the sum by $e^2\sum_{\rm switched}d_i+O(e^3)$, impossible by the second exclusion. These limiting exclusions hold simultaneously for small $e$ because there are finitely many patterns. Thus the sole balanced choices are $A$ and $B$, with sizes $k+1$ and $k+3$. The $k$ matched odd sums force delay at least $2k+1$, exactly the upper bound. Divide all lengths by their total. To realize a nonzero frequency instead, before normalization append the sum of all entries. No quarter-mass subset can use it, and the original balanced subsets now have quarter mass.

For any prescribed $0<\lambda<1$ one can use two spectators. Give the balanced family total mass $\delta$ and append $u=(1-\delta+\lambda)/2$ and $v=(1-\delta-\lambda)/2$. Choose rational $0<\delta<\min(\lambda,(1-\lambda)/3)$. The mass $(1-\lambda)/2$ requires $v$ and excludes $u$, leaving precisely half the original family. All entries stay distinct and remain algebraic for algebraic $\lambda$.

## 4. Small rational examples and a separate rational family

At $n=6$ the lists $\{1,15\}$ and $\{3,3,5,5\}$ both have sum $16$ and inverse sum $16/15$. Only the first list can achieve $16$ using $15$, and complementation forces the second otherwise. Both multiplicities are one. The inverse-cube discrepancy is $1024/1125$. The sharp delay is three. In the skewness model the baseline at zero would be $t^{-2}$. Here the first term is a nonzero real multiple of $|t|^{-5}$, by symmetry and (1).

For arbitrary $m\ge1$ concatenate the blocks $16^j\{1,2,4,7\}$ for $0\le j<m$. Half of the total has digit $7$ in every position and carries are impossible. Exactly two selections per block are possible. At that frequency the sum of normalized stationary products factors into $m$ two-term sums. In each scalar product, Bessel or Airy, the two-term sums start at delay one. The total delay is exactly $m$, which transfers to skewness as before. This gives arbitrarily large delays for **distinct rational** weights, with $q_0=2^m$. The same spectator construction gives a fixed nonzero frequency.

## 5. Mystery ledger · ej + tt

- Settled. Two colliding occupations can hide arbitrarily many orders. The sharp ceiling in terms of their differing entries is $N-3$, reached with distinct positive algebraic lengths and a chosen positive target or at balance. The logarithmic recurrence explains why the phasor and cubic observables agree on this entire stratum despite having different first correction constants.
- Open. A rational construction attaining this two-way ceiling for every odd delay would require control of rational points beyond the implicit function argument. The block construction proves unbounded delay over the rationals with growing multiplicity. No equality of the two observable delays is asserted for general multiple collisions.

## 6. Visual proof and regularity at six observations

For the six-entry example in §4, use an even smooth cutoff around zero excluding the other critical values. Since the real even transform has a nonzero leading $c|t|^{-5}$ with remainder $O(|t|^{-6})$, three derivatives of the density are continuous by absolute Fourier inversion. The fourth derivative in distributions near zero is
\[
 \frac{c}{\pi}\int_1^\infty\cos(tx)\,\frac{dt}{t}+O(1)
 =-\frac{c}{\pi}\log|x|+O(1).
\]
The remainder in the first equality is continuous after inversion. The cosine integral identity follows by splitting at $1/|x|$ and integration by parts at infinity. It holds distributionally as well by truncation, using the integrable local majorant $C+|\log|x||$ for the truncated integrals. Thus the density is $C^3$ and fails to be $C^4$. Its singular term modulo $C^4$ is $-c\,x^4\log|x|/(24\pi)$, since the cosine integral plus $\log|x|$ has a finite two-sided limit. This is the last plate of `visual-proof/hidden-collision.pdf`.

The six plates explain the two-occupation result through this example. They concern the projected planar displacement and the whitened sphere. The case of more than two occupations and the inverse problem are outside the visual proof. Rebuild from the repository root with `nix develop ./papers/skewness-distribution#manuscript-pdf --command make -C notes/C1452/visual-proof -B check`. A fresh standalone reader checked the seven pages including the cover, and the revised plates spell out projection, the product quotient and the differentiated remainder. Rendering checked in color and grayscale. Private working title, with no public landing page.
