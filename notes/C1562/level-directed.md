**Directed result.** Under the stipulated preceding claims, neither minimal even ramification nor a prescribed special level at \(t\) is required for these two arguments. The remaining correction is a sign convention in `06c-boundary.tex`, together with a mistaken row reference. Neither affects the valuation conclusion.

### 1. Geometric levels and incidence

- **LTXZZ 1912.11942v3**, Definition 3.1.11(2–3), Theorem 5.2.5(1), Definition 5.2.6, (5.2), Lemma 5.2.7 and Remark 5.2.8 support `06c-incidence.tex:5–36`. The raised lattice has dual quotient of length one at \(w^+\), with self-dual lattices elsewhere over \(p\). The graph (5.21–22), Notation 5.11.1 and Theorem 5.11.5(3) work on the neat paired category.
- **Peng 2509.18615v1**, Setup 3.7.2, pp. 23–24, imposes the extra hyperspecial condition on the even ambient level at the indicated old places. The diagonal level \(K_{\rm sp}\) may be smaller. Minimal ramification enters separately through Definition 3.6.1(1) and Assumption 3.7.4. Those hypotheses matter for Propositions 3.7.7–8. The revised argument does not invoke those propositions. Fixing compatible sufficiently small levels before determining \(a\) suffices.
- The common torsor argument at lines 36–47 is sound. LTXZZ Definition 3.5.4 explicitly gives the Galois covering and group. Definitions 3.5.7–8 and Notation 5.11.1(1) justify evaluation on one geometric base index, including the trace normalization. No division by the group order occurs.

The corrected \(p^3+1\) and \(c_{d-1}\) coefficients agree with LTXZZ Theorem 5.7.8, Lemma 5.7.4, Proposition A.2.4(2) and Lemma B.3.4. The denominator calculation at lines 173–225 checks out, as do the exceptional contributions at lines 242–267. The odd exclusion still uses the local compatibility input in Peng Lemma 3.5.1's proof and LTXZZ Proposition 5.6.4. That remains a source assumption under (D).

### 2. Supported lifts and signs

**Repair `06c-boundary.tex:122–125,167–181,244–254`.** Saito, *Weight spectral sequences*, p. 4, explicitly defines the cohomological boundary as the **negative** of the map induced by the cone projection. This matters for Proposition 2.2.6.

With the manuscript's differential, write \(p_S(r,s)=s\). For a lift \(v=(r,s)\), let \(a:C\to R\Psi(C_\eta)\) and \(f:C\to M_0\) denote the displayed vertical composites. The finite-level identities are
\[
\begin{aligned}
dr&=-\alpha s,\\
p_\eta(v_\eta)&=a_*[s],&
p_{M_0}(b_1jv)&=f_*[s],\\
Xv_\eta&=\iota_*[Xr],&
N_*b_1jv&=u_*[Xr],\\
d_1t&=-\operatorname{gr}_0 f_*[s].
\end{aligned}
\]
Here \(\iota_*\) is the ambient inclusion into complement cohomology.

The smallest repair is to distinguish the triangle projection \(p_S\) from the cohomological boundary \(-p_S\), and choose the supported lift using \(-p_Cv=[Z]\) consistently with the generic boundary in Liu (2.17–19). Then the vertex specialization has positive sign. Keeping the opposite convention changes the corresponding sign and leaves the valuation unchanged.

At line 169, replace **“bottom arrow”** with **“top arrow”**. The generic complement is \(W_\eta\).

### 3. Factorization and integral passage

The factorization at lines 154–165 works. Make the supported comparison equivariantly before forgetting the action. After forgetting,
\[
\operatorname{Hom}(\Lambda[1],\mathcal R')=0
\]
by ordinary truncation and Saito Proposition 2.2.3. This proves the required equality. Full Galois-equivariant uniqueness is unnecessary. The intermediate constant sheaf is essential.

The two quotient ambiguities at lines 194–237 also check out, using Saito Corollary 2.2.4(2), Proposition 2.2.6 and the indicated split Gysin maps.

For precision at lines 183–192, take the reductions of the **same integral multiplier** at every stage, tensoring the finite diagrams with \(\mathcal O/29^n\mathcal O\) when using its coefficients. Its integral vanishing suffices for the reduced cycle. Finiteness gives Mittag–Leffler exactness and compatible lifts. No identification of finite cohomology with lattice reduction is needed.

Thus the requested boundary valuation \(a<L\) survives the repairs.
