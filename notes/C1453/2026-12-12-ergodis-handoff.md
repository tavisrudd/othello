# C1453 · Mathematics handoff to Ergodis C1669

12 December 2026 · Private. Ergodis C1669 owns the release decision, version, implementation and demonstration. Nothing here changes a software interface. No performance claims. Source paths and git revisions are in Othello.

## 1. Smallest demonstration

Use the phasor prefix first. Accept positive integer steps $b_i$ and $M$, use $B=\sum b_i$, and return $A_j/B^{2j}$ with $A_j=\mathbb E|\sum b_i e^{i\theta_i}|^{2j}$ for $0\le j\le M$. Specify whether the interface returns numerator plus implicit scale or reduced rationals. Test the latter against the former by exact cross multiplication.

1. Compare the factored modular method to direct integer binomial-square convolution for equal, almost equal and additive-collision inputs. Match zeroth moment, normalization and invariance under permutations and common rescaling.
2. Include a signed linear loss. Test the fixed-$B$ adjoint against independent directional derivatives **before** applying the normalization projection. A single-step normalized loss has zero gradient along the simplex, even though the fixed-$B$ integer derivative can be nonzero.
3. At $M\ge n$, use the first $n$ nontrivial phasor moments for the exact polynomial inverse below. A test of the polynomial does not certify a numerical root solver.
4. If also demonstrating the whitened sphere, keep it a separate law. At unequal weights it comes from independent Gaussians with variances $1/w_i$. Verify against the unitriangular and independent Wick oracles and the equal-weight specialization. Use the inverse-factorial transform if the demonstration claims its arithmetic complexity.

See `2026-12-12-exact-transform.md` §§1–5 at b07df0c7e for forward and reverse bounds. Ring-operation counts are quasi-linear in $n+M$ for a prefix and one scalar loss gradient. Their bit cost includes a coefficient-size factor. Even the exact forward output alone can require quadratically many bits in $M$. The small Python correctness oracles in the bundles use schoolbook operations. They do not benchmark the proposed implementation.

## 2. Exact inverse gates

**Phasors.** Let $U(z)=\sum z^j/(j!)^2$. The series $F=\sum A_jz^j/(j!)^2$ satisfies
\[
 (j!)^2[z^j]\log F=C_j\sum b_i^{2j},\qquad
 C_j=(j!)^2[z^j]\log U.
\]
Each $C_j$ is a nonzero integer. With $\theta=z\partial_z$, write $Q=\theta\log U=\sum q_j z^j$. Since $\theta^2 U=zU$, one has $\theta Q=z-Q^2$. Thus $q_1=1$ and for $j>1$,
$j q_j=-\sum_{p=1}^{j-1}q_p q_{j-p}$. Induction gives sign $(-1)^{j-1}$ and nonvanishing. For integrality, $\theta U=Q U$ gives
$C_j=1-\sum_{k<j,\ k\ge1}(k/j)\binom jk^2 C_k$, whose multiplier is $\binom{j-1}{k-1}\binom jk$. This also bounds $|C_j|$ by $(j!)^2$ since the recurrence for $q_j$ gives $|q_j|\le1$ by induction. Recover the power sums and form
$\prod_i(1-b_i^2 z)=\exp(-\sum_{j=1}^n(\sum_i b_i^{2j})z^j/j)$ through degree $n$. Reversing the coefficients gives the monic polynomial on squared integer lengths.

**Whitened sphere.** For $x_i=L/w_i$ as in the exact-transform note, reverse the scaled linear conversion (1) to the raw series $R=\prod A(x_i u)$, with $A(u)$ as in that note. Then
\[
 216^j(2j)![u^j]\log R
   =\kappa_{2j}(G^3)\sum_i x_i^j,\qquad G\sim N(0,1).
\]
The scalar is a positive integer at most $(6j-1)!!$. Pair the stubs of $2j$ labelled cubic vertices. The formal logarithm retains precisely connected diagrams by grouping all diagrams by their connected components. A cycle (two parallel edges when $j=1$) and a matching of the remaining stubs give one such diagram. Recover the first $n-1$ power sums of $x_i$ and the elementary symmetric functions through that degree. The last one follows from $\sum L/x_i=1$, giving $e_n(x)=L e_{n-1}(x)$. Multiplicities are retained. The choice of $L$ is only for integer computation. For inverse identification without supplied denominators, use $L=1$ in the rational transform over characteristic zero and recover the reciprocal-weight polynomial.

**A modular inverse trap.** A prime sufficient for the forward series can divide a logarithmic multiplier in either inverse. Never invert that multiplier without checking it. One option with the known scales is to recover the signed integer logarithmic coefficients first, then divide exactly in the integers. Use the bounds $n(j!)^2 B^{2j}$ and $n(6j-1)!!(LB)^j$ respectively for these coefficients, and the same bounds for the scalar factors. A modulus strictly exceeding twice their maxima with prime base $p>6n+3$ suffices. Here $L$ is the lcm of reduced weight numerators and $B$ is the common phasor or sphere denominator. Use $U_j=L^jD_j m_j$ as sphere input, with $D_j$ as in §3 of the exact-transform note. Never divide the data by $D_j$ modulo the chosen prime. All divisions inside the series, including the reversed conversion scaling $216^j(2j)!$, remain units. The normalized input data for this replay must be supplied as scaled integers before modular reduction. For the final Newton step use the same prime bound and a modulus larger than $2(1+B^2)^n$ or $2(1+LB)^n$ respectively, by the product coefficient bounds. This separates an algebraic inverse on valid exact data from checking that arbitrary noisy numbers are moments.

## 3. Verification inventory

Each named directory has a dated report, deterministic programs, a compact certificate, SHA-256 manifest, explicit commands and independent oracle. Recheck the hashes before the indicated replay from within its directory.

| Bundle | Revision | Replay after `sha256sum -c SHA256SUMS` |
|---|---|---|
| `phasor/` | c2c1debe5 | `python3 -I -B verify.py --check` |
| `sphere/` | b8315f2c1 | `python3 -I -B sphere.py --check` |
| `scaled/` | c9341681b | `python3 -I -B scaled.py --check` |
| `clustering/` | b8e9f995c | `python3 -I -B check.py --check` |
| `inverse/` | f81d7fa3d | `python3 -I -B verify.py --check` |
| `jacobi/` | 63aaa314d | `python3 -I -B check.py --check` and `python3 -I -B oracle.py` |

The approximation options are independent. The exact grid and the antichain argument give a product FPTAS and a true-width EPTAS under squared distortion. The matching FPTAS obstruction is a selection theorem even when a solver need only return a partition. For finite-time absolute error the Gaussian rule has a sharp bound using the first missed moment. For unrestricted laws on $[0,1]$ and input through moment $K-1$, the minimax error is one precisely for a window of radius at least $\pi K$. This lower bound does not apply to a known parametric family. The raw moment matrix can cease to be positive under small noise. Read `2026-12-12-certified-clustering.md`, `2026-12-12-width-gap.md` and `2026-12-12-finite-time.md` before selecting either option.

## 4. Mystery ledger after the final extra-value and adversarial passes

* Settled on exact data. A forward prime need not work in the inverse. The integer lift above avoids losing information. The inverse replay includes divisibility at 11 and 13 and compares the polynomial, including repeated roots, with its direct product. Its sample domain ends at four entries. The proof handles general size.
* Settled scope. The two routes around wide recurrences permit fast prefixes and reverse derivatives. The prefix bit lower bound, hardness of selecting clusters and sharp unrestricted moment threshold answer different questions. The three partial reading reports here (algorithm, approximation and clustering audits) document established techniques including basis conversion and optimal recovery. They give no priority verdict.
* Open. Numeric recovery of nearly repeated parameters from noisy inputs needs a separate conditioning analysis. C1669 owns actual implementations and timings. The evidence here supports correctness fixtures and exact claims only. Nothing in this handoff authorizes publication.
