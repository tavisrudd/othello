**The unique-diametral-pair argument is correct. It gives a useful strengthening of the descent, but I have not proved Action Lemma (A).** Here are the rigorous results and the exact remaining gap.

1. **The graph metric really is the Zelinka metric.**

   Write \(m(G,J)\) for the maximum order of a common induced subgraph. Then
   \[
   \boxed{d_{D_n}(G,J)=n-m(G,J).}
   \]

   For the upper bound, identify a maximum common induced subgraph and replace the remaining vertices one at a time, assigning each replacement its target adjacencies. Consecutive graphs share an \((n-1)\)-vertex card; repetitions of isomorphism classes can be discarded.

   Conversely, along a path of length \(\ell\), track the original vertices through the successive common-card identifications. At most one original vertex disappears per step. The endpoints therefore share an induced subgraph on at least \(n-\ell\) vertices. This proves the lower bound.

   For \(n\ge2\), \(m(E_n,K_n)=1\). Every other distinct pair shares either \(E_2\) or \(K_2\): two nonconstant graphs share both, and a constant graph shares the appropriate one with every graph except its opposite.

   Consequently,
   \[
   \boxed{\{E_n,K_n\}\text{ is the unique pair at distance }n-1.}
   \]
   After composing with complementation if necessary, every automorphism fixes both endpoints and preserves
   \[
   \alpha(G)=n-d(G,E_n),\qquad
   \omega(G)=n-d(G,K_n)
   \]
   for **every** vertex \(G\).

2. **Ambient distances give substantially more than lower-order adjacency.**

   Set \(h=n-1\). For every \(G\in\mathcal G_n\) and \(H\in\mathcal G_h\),
   \[
   \boxed{d_{D_n}(G,F(H))=h-m(G,H).}\tag{1}
   \]

   Indeed, if \(X\in F(H)\), deleting its added vertex from a common induced subgraph of \(G,X\) gives
   \[
   m(G,X)\le m(G,H)+1.
   \]
   Conversely, take a maximum common induced subgraph of \(G,H\), and extend \(H\) by one vertex whose adjacencies on that subgraph match a vertex of \(G\) outside it. The resulting \(X\in F(H)\) shares at least \(m(G,H)+1\) vertices with \(G\). The distance formula proves (1).

   Thus, writing \(\psi=\rho_n(\phi)\), recovered asymmetric fibres satisfy
   \[
   \boxed{m(\phi(G),\psi(H))=m(G,H)}
   \]
   for every \(n\)-vertex \(G\) and every asymmetric \(h\)-vertex \(H\).

   There is also an exact formula for distances between fibres:
   \[
   \boxed{d_{D_n}(F(H),F(J))
      =\max\{0,d_{D_h}(H,J)-1\}.}\tag{2}
   \]
   This follows by maximizing \(m(G,J)\) over extensions \(G\) of \(H\): its maximum is
   \(\min\{h,m(H,J)+1\}\), by the same construction.

   For distinct \(H,J\), equation (2) recovers \(d_{D_h}(H,J)\) exactly. Therefore **\(\rho_n(\phi)\) preserves the full ambient \(D_h\)-metric on asymmetric graphs**, even when shortest paths pass through symmetric graphs. This is stronger than the descent established in the supplied audit.

3. **Endpoint distances do not identify the isolated or universal extensions.**

   Equation (1) gives
   \[
   \min_{G\in F(H)}d(G,E_n)=h-\alpha(H),\qquad
   \min_{G\in F(H)}d(G,K_n)=h-\omega(H).
   \]
   Hence an endpoint-fixing automorphism preserves \(\alpha(H)\) and \(\omega(H)\) on recovered fibres.

   However, suppose \(H\) has an edge. Choose a maximum independent set \(I\) and \(v\notin I\). Compare:
   - \(X_0=H\sqcup K_1\);
   - \(X_1\), obtained by adjoining a new vertex adjacent only to \(v\).

   Both belong to \(F(H)\), and
   \[
   \alpha(X_0)=\alpha(X_1)=\alpha(H)+1,\qquad
   \omega(X_0)=\omega(X_1)=\omega(H).
   \]
   They are nonisomorphic because their edge counts differ. Thus **even the joint distances to both endpoints fail to single out the isolated extension**. Complementation gives the corresponding universal-extension obstruction.

   Even recovering edge count and degree sequence would not finish identification. For every \(h\ge12\), the two trees formed from three paths meeting at a common endpoint, with arm lengths
   \[
   (1,2,h-4)\quad\text{and}\quad(2,3,h-6),
   \]
   are asymmetric and nonisomorphic, but have identical degree sequences, \(h-1\) edges, \(\omega=2\), and \(\alpha=\lceil h/2\rceil\). Their unique degree-three vertex and distinct arm lengths establish asymmetry.

   These examples obstruct particular identification arguments; **they do not disprove (A)**.

4. **The endpoint argument isolates the remaining group exactly.**

   Let \(P_n\) be the subgroup fixing both endpoints, and let \(c\) denote complementation. The endpoint action gives
   \[
   \operatorname{Aut}(D_n)=P_n\rtimes\langle c\rangle.
   \]

   For sufficiently large \(n\),
   \[
   \ker\rho_n\subseteq P_n.
   \]
   To see this, choose an asymmetric tree \(H\) with \(\alpha(H)>2=\omega(H)\); the three-arm tree with lengths \(1,2,h-4\) works for \(h\ge7\). An endpoint-swapping automorphism fixing \(F(H)\) would interchange its minimum distances to the two endpoints, forcing \(\alpha(H)=\omega(H)\), a contradiction.

   Therefore
   \[
   \boxed{
   \operatorname{Aut}(D_n)/\ker\rho_n
   \cong
   \bigl(P_n/\ker\rho_n\bigr)\rtimes C_2.
   }
   \]
   **Action Lemma (A) is precisely the still-unproved assertion**
   \[
   \boxed{P_n=\ker\rho_n.}
   \]
   The unique diametral pair supplies the \(C_2\) factor; it does not eliminate the other factor.

5. **`ej` + `tt` closeout: the next target is ambient incidence rigidity.**

   The strengthened target is to prove that an endpoint-fixing automorphism cannot nontrivially permute asymmetric fibres while preserving their cardinalities, exact intersections, and all relations
   \[
   m(\phi(G),\psi(H))=m(G,H).
   \]
   A proof using this full incidence structure could establish (A) without proving set reconstruction. Simply listing those preserved quantities does not establish that they force \(\psi=1\).

   **Mystery ledger:** endpoint recognition and metric descent are settled; rigidity of the endpoint stabilizer’s action on asymmetric fibres remains unresolved. Faithfulness is a separate question.

   **Vibe:** solid structural progress, but no airtight proof of (A) yet. The workspace is read-only, so these results were not saved or committed.

go C1278 continuation prove rigidity of the endpoint-stabilizer action on asymmetric fibres