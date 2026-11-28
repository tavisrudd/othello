**The requested automorphism theorem is not proved by these inputs.** The double-coset bound completes global asymmetric-fibre recovery, including the large non-fibre clique exclusion. Two genuine gaps remain: determining the action on those fibres, and proving that their pointwise stabilizer is trivial. The second gap includes a set-reconstruction obstruction.

Below is the rigorous assembly and adversarial audit. The filesystem is read-only, so this report has not been saved or committed.

1. **Definitions and the established input.**

   Let \(\mathcal G_k\) denote the isomorphism classes of simple \(k\)-vertex graphs. Write
   \[
   S(G)=\{[G-v]:v\in V(G)\}
   \]
   for the **set** of cards, without multiplicities. The graph \(D_n\) has vertex set \(\mathcal G_n\), with distinct \(G,G'\) adjacent exactly when \(S(G)\cap S(G')\ne\varnothing\).

   For \(H\in\mathcal G_h\), where \(h=n-1\), define
   \[
   F(H)=\{G\in\mathcal G_n:H\in S(G)\}.
   \]
   Every \(F(H)\) is a clique.

   The supplied group-theoretic result is
   \[
   M(m):=\max_{\Gamma\le S_m,\ A,B\subseteq[m]}
   |\Gamma_A\backslash\Gamma/\Gamma_B|
   =O_p(2^m/m^p)
   \quad\text{for every fixed }p>0.
   \tag{1}
   \]
   Here stabilizers are setwise. Its cited primitive-group input is consistent with the published base-size bound: a primitive group not containing \(A_m\) has a base of size at most \(\max\{\sqrt m,25\}\), hence order at most \(m^{\max\{\sqrt m,25\}}\). [Halasi–Liebeck–Maróti](https://arxiv.org/abs/1802.06972)

   Put
   \[
   B_n=2h^2M(h-1).
   \]
   Thus, for every fixed \(q>0\),
   \[
   B_n=O_q(2^h/n^q).
   \tag{2}
   \]
   Constants and the sufficiently-large threshold may depend on \(q\).

2. **Uniform fibre intersections and a stronger fibre-size lemma.**

   **Lemma 1.** For distinct \(H,H'\in\mathcal G_h\),
   \[
   |F(H)\cap F(H')|\le B_n.
   \tag{3}
   \]

   **Proof.** An element of the intersection has distinct deletion vertices \(x,y\), yielding \(H,H'\). Choose the corresponding vertices \(v\in H,w\in H'\); there are at most \(h^2\) choices. Their deletions must be isomorphic to a common graph \(K\).

   With identifications fixed, let \(A,B\subseteq V(K)\) be the neighborhoods of \(v,w\). The gluings, retaining the two distinguished added vertices, are parametrized by
   \[
   \operatorname{Aut}(K)_A\backslash
   \operatorname{Aut}(K)/
   \operatorname{Aut}(K)_B,
   \]
   together with the two choices for the edge between them. Forgetting the distinguished vertices can only reduce the count. Summing proves (3). \(\square\)

   The same argument also controls the loss incurred by forgetting the added vertex.

   **Lemma 2.** Let
   \[
   Q(H)=|\operatorname{Aut}(H)\backslash 2^{V(H)}|
   \]
   be the number of rooted one-vertex extensions. Then
   \[
   Q(H)-B_n\le |F(H)|\le Q(H).
   \tag{4}
   \]

   **Proof.** For \(G\in F(H)\), let \(r_H(G)\) be the number of \(\operatorname{Aut}(G)\)-orbits of vertices whose deletion gives \(H\). Rooted extensions give
   \[
   Q(H)=\sum_{G\in F(H)}r_H(G).
   \]
   Thus the loss is \(\sum_G(r_H(G)-1)\).

   If \(r_H(G)=r\ge2\), choose a vertex from one deletion-vertex orbit and one from each of the other \(r-1\) orbits. These give at least \(r-1\) distinct isomorphism classes of ordered, doubly rooted graphs \((G,x,y)\), with \(x\ne y\) and both deletions isomorphic to \(H\).

   Apply the preceding gluing count with \(H'=H\). The number of all such doubly rooted classes is at most \(B_n\). This bounds the loss and proves (4). \(\square\)

   In particular, **uniformly over every asymmetric \(H\)**,
   \[
   2^h-B_n\le |F(H)|\le2^h.
   \tag{5}
   \]
   No asymmetry assumption on its cards is needed.

3. **Audit (a): every sufficiently large clique is contained in a fibre.**

   **Lemma 3.** If a clique \(C\subseteq D_n\) is not contained in any fibre, then
   \[
   |C|\le n^2B_n.
   \tag{6}
   \]

   **Proof.** Fix \(G_0\in C\). Its at most \(n\) card fibres cover \(C\): every other member is adjacent to \(G_0\), and \(G_0\) itself belongs to these fibres.

   For each covering fibre \(F(H)\), choose
   \(G_H\in C\setminus F(H)\). Every member of \(C\cap F(H)\) shares a card with \(G_H\). None of \(G_H\)'s cards is \(H\), so (3) gives
   \[
   |C\cap F(H)|\le nB_n.
   \]
   Summing over the covering fibres proves (6). \(\square\)

   Consequently, for every fixed \(q>0\),
   \[
   \max_{\substack{C\text{ clique}\\C\text{ contained in no fibre}}}|C|
   =O_q(2^{n-1}/n^q).
   \tag{7}
   \]

   **Your explicit threshold is covered:** choose \(q>4\). For sufficiently large \(n\), every clique of size at least \(2^{n-1}/n^4\) is contained in a fibre. If it is maximal, it equals that fibre.

   This does **not** assert that every small maximal clique is a fibre.

4. **Audit (b): the symmetric-fibre threshold is \(3/4\), not \(1/2\).**

   If \(|\operatorname{Aut}(H)|=a\ge2\), every nonidentity permutation fixes at most \(2^{h-1}\) subsets. Burnside gives
   \[
   |F(H)|\le Q(H)
   \le \frac{2^h+(a-1)2^{h-1}}a
   =\left(\frac12+\frac1{2a}\right)2^h
   \le\frac34\,2^h.
   \tag{8}
   \]

   **The constant \(3/4\) is asymptotically sharp.** Take
   \[
   H=R\sqcup2K_1,
   \]
   where \(R\) is asymmetric and has no isolated vertices. Such \(R\) exist at every sufficiently large order, for example by the elementary random-graph argument in the supplied push note. Then \(\operatorname{Aut}(H)\) consists precisely of the identity and the transposition of the isolated vertices. Hence
   \[
   Q(H)=\frac{2^h+2^{h-1}}2=\frac34\,2^h.
   \]
   Lemma 2 yields
   \[
   |F(H)|=\left(\frac34-o(1)\right)2^h.
   \tag{9}
   \]
   Thus the suggested universal bound \((1/2+o(1))2^h\) is false.

   Combining (3), (5), (6), and (8) proves:

   **Global asymmetric-fibre recovery theorem.** For all sufficiently large \(n\), the maximal cliques of \(D_n\) with size
   \[
   >\frac34\,2^{n-1}
   \]
   are exactly the fibres \(F(H)\) with \(H\) asymmetric.

   **Maximality check.** Extend an asymmetric fibre to a maximal clique \(C\). Its size exceeds the non-fibre bound, so \(C\subseteq F(H')\) for some \(H'\). If \(H'\ne H\), (3) contradicts the lower bound (5). Thus \(C=F(H)\).

   This proves the characterization in the full ambient graph, without the false core-extension assertion in the original report.

5. **Audit (c): fibre-intersection duality works exactly as required—but only on the recovered family.**

   For distinct \(H,H'\in\mathcal G_h\),
   \[
   F(H)\cap F(H')\ne\varnothing
   \iff H\sim H'\text{ in }D_h.
   \tag{10}
   \]

   **Proof.** A common extension has distinct deletion vertices, whose simultaneous deletion gives a common \((h-1)\)-card. Conversely, glue representatives of \(H,H'\) along a common \((h-1)\)-card, choosing either value for the edge between the two remaining vertices. \(\square\)

   No additional condition is needed for **full fibres**. The distinctness hypothesis excludes the diagonal. Restricting the extensions to a special core would require an additional existence argument; the push note shows that such an argument can fail.

   Let \(\mathcal A_h\subseteq\mathcal G_h\) be the asymmetric graphs. Global recovery gives a well-defined homomorphism
   \[
   \rho_n:\operatorname{Aut}(D_n)
   \longrightarrow \operatorname{Aut}(D_h[\mathcal A_h]),
   \qquad
   \phi(F(H))=F(\rho_n(\phi)(H)).
   \tag{11}
   \]
   Distinct asymmetric graphs have distinct fibres by (3) and (5); applying \(\phi^{-1}\) proves bijectivity. Equation (10) proves adjacency preservation in both directions.

   **This is the end of the established descent.** Its target is the asymmetric induced subgraph, not all of \(D_h\).

6. **Audit (d): asymmetric-card data do not determine every graph—even when nonempty.**

   Write \(S_{\mathcal A}(G)=S(G)\cap\mathcal A_h\). If \(\rho_n(\phi)=1\), then
   \[
   S_{\mathcal A}(\phi(G))=S_{\mathcal A}(G).
   \tag{12}
   \]
   Injectivity of this signature would imply \(\phi=1\), but that injectivity is false.

   First,
   \[
   S_{\mathcal A}(E_n)=S_{\mathcal A}(K_n)=\varnothing.
   \]
   Cycles and sufficiently large complete bipartite graphs likewise have no asymmetric cards. Thus asymmetric-fibre membership alone cannot distinguish these vertices.

   There is also a nonempty-signature obstruction. Take a sufficiently large asymmetric scaffold \(R\) of minimum degree at least \(6\), and \(a\in V(R)\). Form:

   - \(G_-\): add two leaves \(p,q\), both attached to \(a\);
   - \(G_+\): additionally add the edge \(pq\);
   - \(H\): add just one leaf at \(a\).

   Degree distinctions and rigidity of \(R\) make \(H\) asymmetric. Deleting \(p\) or \(q\) from either graph gives \(H\). Every other deletion retains the automorphism interchanging \(p,q\). Therefore
   \[
   S_{\mathcal A}(G_-)=S_{\mathcal A}(G_+)=\{H\},
   \qquad G_-\not\cong G_+.
   \tag{13}
   \]

   These are not even twins in \(D_n\). Set \(Y=R\sqcup2K_1\). Deleting \(a\) shows \(Y\sim G_-\). Every card of \(Y\) contains an isolated vertex, whereas no card of \(G_+\) does, so \(Y\not\sim G_+\).

   This disproves signature-based uniqueness, **not** kernel triviality: other adjacency information might force both vertices individually. Such a forcing theorem remains to be proved.

   There is a stronger necessary obstruction:

   **Proposition.** If \(\operatorname{Aut}(D_n)=\langle\text{complementation}\rangle\) for \(n\ge4\), then every \(n\)-vertex graph is determined by its set-deck.

   **Proof.** Suppose distinct \(G,G'\) have \(S(G)=S(G')\). They are adjacent and have identical adjacency to every other vertex of \(D_n\). Their transposition, fixing everything else, is therefore an automorphism.

   Neither can be \(E_n\) or \(K_n\), whose set-decks uniquely determine them. This transposition fixes \(E_n,K_n\), whereas complementation swaps them. It is consequently an extra automorphism, a contradiction. \(\square\)

   Thus the requested eventual full automorphism theorem entails eventual set reconstruction. Recovering all fibres would still leave this obstruction.

7. **Audit (e): no valid induction or complement identification has yet been supplied.**

   Two independent issues prevent the proposed induction:

   - Equation (11) gives an automorphism of \(D_h[\mathcal A_h]\). The supplied results do not show that it extends to \(D_h\), or that its action is identity/complementation.
   - Even hypothetical descent to all of \(D_h\), followed by normalization to the identity there, would only imply preservation of every set-deck. Concluding pointwise identity requires another theorem.

   Moreover, a recovery theorem valid only above an unspecified threshold cannot be combined directly with the reported \(D_5\) computation. Every intervening descent step and its hypotheses would need proof.

   **The exact remaining lemmas for this route are:**

   **Action lemma.** For all sufficiently large \(n\), every \(\phi\in\operatorname{Aut}(D_n)\) satisfies, with one common \(\varepsilon\in\{0,1\}\),
   \[
   \phi(F(H))=F(\overline{\phantom H}^{\,\varepsilon}H)
   \quad\text{for every asymmetric }H.
   \tag{A}
   \]

   **Faithfulness lemma.** For all sufficiently large \(n\), an automorphism fixing every asymmetric fibre setwise fixes every vertex of \(D_n\):
   \[
   \ker\rho_n=1.
   \tag{K}
   \]

   These formulations require only the **liftable** actions on the asymmetric subgraph; proving its entire automorphism group is \(C_2\) would be stronger than necessary.

   Given (A) and (K), the requested proof is immediate and noncircular: compose \(\phi\) with complementation when necessary, apply (K), and observe that complementation is nontrivial because it swaps \(E_n,K_n\). **Neither (A) nor (K) follows from the supplied estimates.**

8. **Hostile-referee verdict and `ej` + `tt` closeout.**

   **Recommendation:** reject the claimed full automorphism theorem as presently proved; retain the global asymmetric-fibre recovery theorem as a rigorous structural result.

   The useful closeout upgrade is Lemma 2: fibre size uniformly approximates the number of rooted extension orbits. It both strengthens the assembly and proves that the \(3/4\) symmetric threshold is sharp.

   **Mystery ledger:**

   | Issue | Status |
   |---|---|
   | Non-fibre cliques of size \(\ge2^{n-1}/n^4\) | Excluded for sufficiently large \(n\) |
   | Uniform recovery of all asymmetric fibres | Proved |
   | Universal symmetric-fibre threshold | Sharp leading constant \(3/4\); proposed \(1/2\) false |
   | Intersection nonemptiness equals lower-order adjacency | Proved for distinct graphs and full fibres |
   | Asymmetric-card signatures determine all vertices | False, including nonempty signatures |
   | Liftable action is identity/complementation | Open: (A) |
   | Pointwise stabilizer of recovered fibres is trivial | Open: (K); entails set reconstruction |
   | Base-case induction | Not established |

   **Vibe:** the large-clique problem is resolved; the full automorphism claim still has substantial, precisely identified rigidity gaps. Highest EV is to attack (K) with information beyond asymmetric-card membership; further improvement of \(M(m)\) does not address that obstruction.

go C1278 continuation resolve asymmetric-fibre action and faithfulness gaps