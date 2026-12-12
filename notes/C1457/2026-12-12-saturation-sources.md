# C1457 private source check — 2026-12-12

Scope covers rational global invariant cycles for a projective family over
(\mathbb P^1_{\mathbb C}) and the integral diagonal form of the inclusion map
from (k)-subsets to ((k+2))-subsets. Three works were consulted at the
locations below.

## Global invariant cycles

Pierre Deligne, *Théorie de Hodge II*, Publ. Math. IHÉS **40** (1971),
5–57. Theorem (4.1.1)(ii), p. 40, gives the surjectivity. The opening
of its proof identifies the target with monodromy invariants, and the proof
of Corollary (4.1.2), p. 42, explicitly identifies the fixed part in a fibre
with the image of restriction. [DOI 10.1007/BF02684692](https://doi.org/10.1007/BF02684692).
[Open Numdam full text](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf).
Checked the relevant passages in the web text and the local cache
(`10.1007/BF02684692`, PDF SHA-256
`748edefb44fded8af67869abfed87062d66977d25b5d12f7d014f1810a063c3f`).

Deligne takes a smooth separated complex base (S), a smooth proper
morphism (g\colon Y\to S), and a smooth compactification (\overline Y)
of (Y). In every degree (j), the canonical map
\[
H^j(\overline Y,\mathbb Q)\longrightarrow H^0(S,R^j g_*\mathbb Q)
\]
is surjective. For connected (S), evaluation at (s) identifies the target
with (H^j(Y_s,\mathbb Q)^{\pi_1(S^{\mathrm{an}},s)}), and the
composite into (H^j(Y_s,\mathbb Q)) is restriction.

For a surjective morphism (f\colon X\to \mathbb P^1_{\mathbb C}) with (X)
a smooth projective variety, take the nonempty Zariski open smooth locus
in the base (U), (Y=f^{-1}(U)), (g=f|_Y), and
(\overline Y=X). Properness is preserved by restriction to (U), and
(Y) is dense in (X). With (F=f^{-1}(s)) for (s\in U) and
(d=\dim_{\mathbb C} F), this gives
\[
\operatorname{im}\bigl(H^d(X,\mathbb Q)\longrightarrow H^d(F,\mathbb Q)\bigr)
=H^d(F,\mathbb Q)^{\pi_1(U^{\mathrm{an}},s)}.
\]
The group acts by the full smooth-family monodromy. The singular fibres may
be arbitrary. On the free integral cohomology lattice of (F), the saturation
of the integral restriction image equals the fixed lattice, by intersecting
the displayed rational equality with that lattice. Equality of the
unsaturated integral image with that fixed lattice requires separate input.

## Integral inclusion matrix

Richard M. Wilson, *A Diagonal Form for the Incidence Matrices of t-Subsets
vs. k-Subsets*, European J. Combin. **11** (1990), 609–615.
Theorem 2, p. 610, with the matrix and integral-equivalence conventions on
pp. 609–610 and the proof in §4, pp. 613–614.
[DOI 10.1016/S0195-6698(13)80046-7](https://doi.org/10.1016/S0195-6698%2813%2980046-7).
Checked the [publisher PDF web text](https://www.sciencedirect.com/science/article/pii/S0195669813800467/pdf#page=2).
The DOI was a local cache miss. The web extraction garbles the column
dimension in Theorem 2. The defining column set on p. 609 and the dimensions
in §4 both give (\binom{v}{q}) columns, where (q) denotes Wilson's (k).

In this notation, (W_{t,q}(v)) has one row per (t)-subset (T) and one
column per (q)-subset (Q), with entry (1_{T\subseteq Q}). For
(0\le t\le q\le v-t), Wilson gives a rectangular diagonal form under
unimodular integer row and column transformations. For (0\le i\le t),
its diagonal entry (\binom{q-i}{t-i}) occurs
(\binom vi-\binom v{i-1}) times, with (\binom v{-1}=0).
The diagonal entries need not be in Smith divisibility order.

As a cross-check, E. Ghorbani, G. B. Khosrovshahi, Ch. Maysoori and
M. Mohammad-Noori, *Inclusion Matrices and Chains*, J. Combin. Theory
Ser. A **115** (2008), 878–887, give a chain proof of the same statement
in Corollary 3 of the [open preprint arXiv:0709.3144v1](https://arxiv.org/abs/0709.3144v1).
Checked the cached preprint text under `arXiv:0709.3144`, PDF SHA-256
`d758fb30fa8d7c3b9d799b51239436ac8d2930eb743efa93ee4a34a6576d4801`.

Set (v=n, t=k, q=k+2). The hypothesis is precisely (k\ge0) and
(2k+2\le n), including equality. Let (M_r) be the free abelian
group on the (r)-subsets of ([n]). The map
(I\colon M_k\to M_{k+2}) sending (T) to the sum of its
((k+2))-supersets, each with coefficient one, is represented in
column-vector convention by (W_{k,k+2}(n)^{\mathsf T}).
Transposing the unimodular equivalence gives the same diagonal entries,
now in a (\binom n{k+2})-by-(\binom nk) matrix.
\[
d_i=\binom{k+2-i}{k-i}=\binom{k+2-i}{2},\qquad
m_i=\binom ni-\binom n{i-1},\qquad 0\le i\le k.
\]
The multiplicities sum to (\binom nk), and the entries run from
(\binom{k+2}{2}) to (1). The quotient of the saturated image by the
image is (\bigoplus_{i=0}^k(\mathbb Z/d_i\mathbb Z)^{m_i}), with index
(\prod_{i=0}^k d_i^{m_i}) in the saturation.

For a map defined by two successive unsigned one-step additions, each
superset is reached in two orders, so that map is (2I). Multiplication
by ((\sum_j x_j)^2) in the commutative square-zero algebra
(\mathbb Z[x_1,\ldots,x_n]/(x_1^2,\ldots,x_n^2)) has the same
normalization in the squarefree monomial bases. Its diagonal entries
are (2d_i) with the same multiplicities. These lattice conclusions
apply in the stated subset modules. An application to a geometric orbit
requires an integral identification of the map and its ambient lattice.
