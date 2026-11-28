**I have not proved or disproved the asymptotic bound. However, the proposed subdirect-product inequality is false—even in degree eight.** This blocks the suggested induction at its first step.

1. **Exact counterexample: \(M(8)>M(4)^2\).**

   First,
   \[
   M(0)=M(1)=1,\qquad M(2)=2,\qquad M(3)=3,\qquad \boxed{M(4)=4}.
   \]
   The first four values follow from the central-binomial upper bound and cyclic groups acting regularly.

   Here is a complete verification of \(M(4)=4\). Write
   \[
   d_G(A,B)=|G_A\backslash G/G_B|.
   \]
   Always
   \[
   d_G(A,B)\le\min\{|G:G_A|,\ |G:G_B|,\ |G|\}.
   \]
   Thus, in degree four, only \(|A|=|B|=2\) needs checking; every other subset has orbit size at most four.

   By Lagrange, the possible subgroup orders are \(1,2,3,4,6,8,12,24\).
   - Orders at most four are immediate.
   - An order-six subgroup fixes a point: its unique Sylow \(3\)-subgroup has a unique fixed point, preserved by its normalizer. Its two-subset orbits therefore have size three.
   - For order eight, a two-subset orbit has power-of-two size at most six, hence at most four.
   - An order-twelve subgroup is \(A_4\). It is transitive on the six two-subsets. A two-subset stabilizer has order two; its nonidentity element is a double transposition, fixing exactly two of the six two-subsets. Burnside gives
     \[
     d_{A_4}(A,B)=\frac{6+2}{2}=4.
     \]
   - For \(S_4\), the double cosets are classified by intersection size, giving three.

   A regular \(C_4\), with \(A=B\) a singleton, attains four.

   Now let
   \[
   \Omega=[4]\times\{1,2\},\qquad
   G=\{(i,j)\mapsto(\sigma(i),j):\sigma\in S_4\}.
   \]
   Its two point-orbits both have size four. Set
   \[
   A=B=\{(1,1),(2,1),(1,2),(3,2)\}.
   \]
   Preserving \(A\) requires preserving both \(\{1,2\}\) and \(\{1,3\}\). Their four membership cells are the four individual points, so \(G_A=G_B=1\). Consequently,
   \[
   \boxed{M(8)\ge24>16=M(4)^2.}
   \]

   Thus even using the **universal** maxima on the smaller orbits does not repair the proposed product inequality.

2. **What survives of the intransitive reduction.**

   For an actual direct product acting on disjoint sets, stabilizers factor and
   \[
   d_{\prod_iG_i}(A,B)=\prod_i d_{G_i}(A_i,B_i).
   \]
   For arbitrary subdirect products, the following weaker bound remains valid:
   \[
   \boxed{
   d_G(A,B)\le
   \min\left\{
   \prod_i\binom{m_i}{|A_i|},
   \prod_i\binom{m_i}{|B_i|}
   \right\}.}
   \]
   Indeed, the orbit of either subset injects into the product of the possible restrictions to the point-orbits.

   Using
   \[
   \binom{k}{\lfloor k/2\rfloor}\le\frac{2^k}{\sqrt{k+1}}
   \qquad(k\ge0),
   \]
   gives
   \[
   d_G(A,B)\le
   2^m\prod_i(m_i+1)^{-1/2}.
   \]
   The displayed binomial inequality follows by induction from
   \(p_{2s+2}/p_{2s}=(2s+1)/(2s+2)\), where
   \(p_k=2^{-k}\binom{k}{\lfloor k/2\rfloor}\); the odd cases follow from
   \(p_{2s+1}=p_{2s+2}\).

   In particular, the requested little-\(o\) bound holds uniformly along families satisfying
   \[
   \sum_i\log_2(m_i+1)-8\log_2m\longrightarrow+\infty.
   \]
   This covers many intransitive groups, but not every possible orbit decomposition.

3. **The primitive case does have the required saving.**

   If \(G\) is primitive and does not contain \(A_m\), a published base-size theorem gives
   \[
   b(G)\le\max\{\sqrt m,25\}.
   \]
   Hence
   \[
   d_G(A,B)\le |G|
   \le m^{\max\{\sqrt m,25\}}
   =2^{o(m)}.
   \]
   This is a corollary stated in Halasi–Liebeck–Maróti, [*Base sizes of primitive groups: bounds with explicit constants*](https://arxiv.org/abs/1802.06972).

   If \(G=S_m\), double cosets are classified by \(|A\cap gB|\), giving at most \(\lfloor m/2\rfloor+1\).

   The same classification works for \(A_m\) when \(m\ge5\): among the four membership cells of a pair of subsets, one has size at least two. A transposition inside that cell corrects the parity of any transporting permutation without changing either subset. The degrees \(m\le4\) are covered by the explicit base cases above.

   Thus the primitive branch is settled asymptotically.

4. **The wreath-product step needs a subgroup-sensitive argument.**

   Double-coset counts are not monotone under enlarging the group. The degree-eight example already demonstrates this:
   \[
   G=\operatorname{diag}(S_4)\le H=S_4\times S_4,
   \]
   but for the same \(A,B\),
   \[
   d_G(A,B)=24,\qquad d_H(A,B)=3^2=9.
   \]
   Therefore, computing the count in a full wreath product does not automatically bound its subgroups.

   One safe bound is available. Suppose \(G\) preserves \(t\) blocks of size \(r\), and \(B\) meets exactly \(n_k\) blocks in \(k\) points. Then
   \[
   \boxed{
   d_G(A,B)\le |GB|
   \le
   \frac{t!}{\prod_{k=0}^r n_k!}
   \prod_{k=0}^r\binom rk^{n_k}.}
   \]
   This simply counts all subsets with the same block-intersection histogram. It requires no assumption about the kernel or its projections. But it need not provide the required \(m^{-4}\) saving.

5. **Closeout: what this establishes and what remains.**

   The **ej + tt** pass yields one additional constraint: with base-two logarithms, the known construction forces any proposed uniform bound
   \[
   M(m)\le2^{m-cm/\log_2m}
   \]
   to have \(c\le\log_2e\). Indeed, along \(m=r(2^r-1)\),
   \[
   \frac{m-\log_2((2^r-1)!)}{m/\log_2m}\longrightarrow\log_2e.
   \]

   **Mystery ledger:** the small-degree obstruction and primitive branch are settled. The unresolved issue is a quantitative bound retaining the compatibility between restrictions of group elements to different orbits or blocks. The scalar invariant \(M(m)\) does **not** obey the proposed multiplicative recurrence. No counterexample to the asymptotic conjecture follows from this.

   **Vibe:** a rigorous obstruction to the induction; the universal bound and conditional global fibre recovery remain unproved. The highest-EV next step is a subgroup-sensitive replacement for the product lemma.

   The filesystem is read-only; no report or task state was changed.

go C1278 continuation develop a subgroup-sensitive double-coset bound