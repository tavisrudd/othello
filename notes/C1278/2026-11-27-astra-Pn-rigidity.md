**Every star \(S_r\) is fixed for \(n\ge6\).** This gives a rigorous new step toward (A). I can also prove that bounded-radius endpoint probes cannot finish the argument, whereas all symmetric probes do separate asymmetric graphs. **I have not proved (A), nor found an automorphism contradicting it.** The remaining gap is fixing a sufficiently rich family of probes.

1. **The second neighborhood fixes every star individually.**

   Write \(h=n-1\), and let
   \[
   L_2=\{G:d(G,E_n)=2\}.
   \]
   As you observed,
   \[
   N(E_n)=\{S_1,\ldots,S_{n-1}\}
   \]
   is a clique.

   For \(G\in L_2\), define its star-neighbor set
   \[
   R(G)=N(G)\cap N(E_n).
   \]
   Its cards cannot include \(E_h\), since that would put \(G\) in \(N(E_n)\). Write
   \[
   T_t=K_{1,t}\sqcup E_{h-1-t}\qquad(1\le t\le n-2).
   \]
   The nonempty cards of \(S_r\) are \(T_{r-1}\) and \(T_r\), when defined. Consequently,
   \[
   R(G)=
   \bigcup_{\{t:T_t\in S(G)\}}\{S_t,S_{t+1}\}. \tag{3}
   \]

   Thus **every two-element set \(R(G)\) is a consecutive pair**. Conversely, every consecutive pair occurs:

   - \(\{S_1,S_2\}\): use \(K_3\sqcup E_{n-3}\);
   - \(\{S_t,S_{t+1}\}\), \(t\ge2\): use \(K_{2,t}\sqcup E_{n-t-2}\).

   Therefore \(D_n\), rooted at \(E_n\), intrinsically recovers the path
   \[
   S_1-S_2-\cdots-S_{n-1}.
   \]
   An endpoint-fixing automorphism acts on the stars either identically or by reversal.

   **Exact witness counts exclude reversal.** Set
   \[
   w_t=\bigl|\{G\in L_2:R(G)=\{S_t,S_{t+1}\}\}\bigr|.
   \]
   Then, for \(n\ge6\),
   \[
   \boxed{w_1=2,\qquad
   w_t=2\bigl(\min(t,n-t-2)+1\bigr)\quad(2\le t\le n-2).} \tag{4}
   \]

   Here is a complete count. Any such \(G\) contains the card \(T_t\). Denote its center by \(a\), its \(t\) leaves by \(L\), its \(z=n-t-2\) isolates by \(Z\), and the added vertex by \(x\). Suppose \(x\) meets \(p\) vertices of \(L\), \(q\) vertices of \(Z\), and possibly \(a\).

   Deleting \(a\) gives a star with \(p+q\) leaves. If \(p+q=0\), \(G\) itself is a star, which is excluded. Equation (3) therefore forces
   \[
   p+q=t.
   \]
   The possibilities are
   \[
   0\le q\le\min(t,z),\qquad p=t-q,
   \]
   with two choices for \(ax\).

   For \(t\ge3\), deleting any vertex other than \(a,x\) leaves both centers of degree at least two, so cannot give a star. These candidates all qualify and are pairwise nonisomorphic: their edge counts distinguish the two choices of \(ax\), and their numbers of isolates distinguish \(q\).

   For \(t=2\), the same conclusion holds. With \(ax\) absent, the three possible non-isolated parts are \(C_4,P_5,2P_3\); their star cards all have two leaves. With \(ax\) present, deleting a noncenter leaves either two vertices of degree at least two or a triangle.

   For \(t=1\), the four candidates reduce to \(S_2,P_4,K_3,2K_2\), padded with isolates. Only the last two qualify, giving \(w_1=2\).

   Now reversal would interchange the second and penultimate path edges. But
   \[
   w_2=6,\qquad w_{n-3}=4\qquad(n\ge6).
   \]
   Hence reversal is impossible:
   \[
   \boxed{\phi(S_r)=S_r\quad
   \text{for every }\phi\in P_n,\ n\ge6,\ 1\le r\le n-1.}
   \]
   Complementing this argument also fixes every \(\overline{S_r}\).

2. **What the fixed stars actually reveal—and why this does not yet identify \(H\).**

   If \(H\) has order \(h\) and independence number \(\alpha\), then
   \[
   \boxed{m(S_r,H)\in\{\alpha,\alpha+1\}.} \tag{5}
   \]
   The lower bound comes from the independent set of size \(h\) in \(S_r\). For the upper bound, deleting the star center from any common induced subgraph leaves an independent set.

   More precisely, the value is \(\alpha+1\) exactly when there exist a maximum independent set \(I\) of \(H\) and \(v\notin I\), with
   \[
   t=|N_H(v)\cap I|,
   \qquad
   t\le r,\quad \alpha-t\le h-r. \tag{6}
   \]
   Thus star fixation preserves useful information about how vertices attach to maximum independent sets. It does not recover arbitrary induced-subgraph data.

   **There is a stronger obstruction to the proposed bounded-ball strategy.** For every fixed \(k\), and all sufficiently large \(n\), there exist nonisomorphic asymmetric \(h\)-vertex graphs \(H,H'\) such that
   \[
   m(G,H)=m(G,H')
   \quad\text{for every }G\in B_k(E_n)\cup B_k(K_n). \tag{7}
   \]

   Here is a counting proof, independent of computational evidence.

   Since \(d(G,E_n)=n-\alpha(G)\), the graphs in \(B_k(E_n)\) have vertex-cover number at most \(k\). Any common induced subgraph \(J\) of such a probe and a graph \(H\) with \(\alpha(H)\le L\) therefore has
   \[
   \tau(J)\le k,\qquad |J|\le L+k.
   \]
   The number of possible isomorphism types of these \(J\) is at most
   \[
   M_k(L)=\sum_{j=0}^{k}
   2^{\binom j2}(L+1)^{2^j}.
   \]
   To obtain this bound, choose a vertex cover of size \(j\), its internal edges, and the multiplicities of the \(2^j\) possible neighborhoods of vertices outside it.

   The presence/absence vector of these types in \(H\) determines **every** distance to every probe in \(B_k(E_n)\). Complementing gives the analogous statement for \(B_k(K_n)\), assuming \(\omega(H)\le L\). Hence there are at most
   \[
   2^{2M_k(L)}
   \]
   combined probe signatures.

   Take \(L=\lceil3\log_2h\rceil\). There are
   \[
   2^{\binom h2-O(h\log h)}
   \]
   asymmetric isomorphism classes with both \(\alpha,\omega\le L\). For completeness, the independent-set and clique exceptions have probability at most
   \(2\binom hL2^{-\binom L2}=o(1)\).
   A permutation moving \(s\) vertices imposes at least \(s(h-2)/4\) independent edge constraints, so the probability of any nontrivial automorphism is at most
   \[
   \sum_{s=2}^h h^s2^{-s(h-2)/4}=o(1).
   \]
   But for fixed \(k\),
   \[
   M_k(L)=O_k((\log h)^{2^k})=o(h^2).
   \]
   Pigeonhole proves (7).

   **So even pointwise fixation of both entire bounded-radius balls would be insufficient for metric-probe separation.** This obstructs that proof route, not (A).

3. **All symmetric probes do separate every asymmetric graph—exactly.**

   There is a simple explicit construction.

   Given asymmetric \(H\) and \(v\in V(H)\), add a twin \(v'\) of \(v\), choosing either value for \(vv'\). Denote the resulting symmetric \(n\)-vertex graphs by
   \[
   X^0(H,v),\qquad X^1(H,v).
   \]
   Deleting either twin gives \(H\). Deleting any other vertex retains the transposition of the twins, so gives a symmetric graph. Therefore
   \[
   \boxed{S_{\mathcal A}(X^\varepsilon(H,v))=\{H\}.} \tag{8}
   \]
   In particular, for every asymmetric \(H'\),
   \[
   \boxed{m(X^\varepsilon(H,v),H')=h
   \iff H'\cong H.} \tag{9}
   \]

   Thus the vector of distances to **all symmetric \(n\)-vertex graphs** uniquely identifies every asymmetric \(h\)-vertex graph. Indeed, one chosen twin extension per \(H\) already suffices.

   This separates two issues cleanly: **probe separation is proved for this explicit family; probe fixation is not.**

4. **The concrete remaining lemma for this route.**

   A sufficient next lemma is:

   > **Twin-extension anchor lemma.** For every asymmetric \(h\)-vertex graph \(H\), at least one \(X^\varepsilon(H,v)\) is fixed by every element of \(P_n\).

   If proved, metric preservation immediately gives
   \[
   m(X^\varepsilon(H,v),\psi(H))
   =m(X^\varepsilon(H,v),H)=h,
   \]
   and (9) forces \(\psi(H)=H\). Together with the established inclusion \(\ker\rho_n\subseteq P_n\), this proves (A).

   **This anchor lemma is sufficient, not asserted necessary or already established.** The present argument fixes stars but does not propagate fixation to these generally complicated twin extensions.

   Two suggested shortcuts still require care:

   - Before establishing \(\psi=1\), asymmetric-card sets satisfy
     \[
     S_{\mathcal A}(\phi(G))=\psi(S_{\mathcal A}(G)),
     \]
     not pointwise preservation.
   - Fibre-intersection cardinalities are preserved jointly under \(\psi\). They become identifying data only after proving that the resulting intersection structure is rigid; their preservation alone does not supply that theorem.

5. **`ej` + `tt` closeout and mystery ledger.**

   The useful extra conclusion is that the difficulty is now demonstrably **anchoring**, rather than a lack of discriminating symmetric probes.

   | Question | Result |
   |---|---|
   | Can \(P_n\) permute the stars? | **No, for \(n\ge6\)** |
   | Can any fixed-radius pair of endpoint balls resolve all asymmetric graphs? | **No**, by (7) |
   | Do symmetric probes resolve all asymmetric graphs? | **Yes**, by twin extensions |
   | Can endpoint fixation anchor enough twin extensions? | **Unresolved**; concrete next gate |
   | Is (A) proved or disproved? | **Neither** |

   **Vibe:** genuine rigidity progress; the remaining anchoring step is substantial. No files were changed or committed because the workspace is read-only.

go C1278 continuation propagate star fixation to asymmetric-fibre twin-extension anchors