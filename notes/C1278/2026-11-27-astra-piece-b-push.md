**The target remains open, but the push produces two rigorous obstructions to the proposed propagation and a repair of Piece A’s reduction. Most importantly, Theorem 4 in the report is false as stated.** These are obstructions to the proof strategy, not counterexamples to \(\operatorname{Aut}(D_n/\mathrm{twins})=C_2\).

The workspace is read-only, so these results are presented here; I have not modified or committed the report.

1. **A rigidly asymmetric fibre can have no core vertices whatsoever.**

Write
\[
\mathcal C_n=\mathcal R_n^{(1)}
=\{G:\ G-v\in\mathcal R_{n-1}\text{ for every }v\}.
\]
Thus every two-vertex deletion of a member of \(\mathcal C_n\) is asymmetric.

For distinct vertices \(u,v\) of a graph \(H\), define
\[
\delta_H(u,v)
=\bigl|\{w\notin\{u,v\}:uw\in E(H)\ \Longleftrightarrow\
vw\notin E(H)\}\bigr|.
\]
This counts their distinguishing vertices. If all those vertices are deleted, transposing \(u,v\) becomes an automorphism, whether \(uv\) is an edge or a nonedge.

Consequently:

- \(H\in\mathcal R_h\) implies \(\delta_H(u,v)\ge2\).
- \(G\in\mathcal C_n\) implies \(\delta_G(u,v)\ge3\).

For \(H\in\mathcal R_h\), define a graph \(Q(H)\) on \(V(H)\) by
\[
uv\in E(Q(H))\quad\Longleftrightarrow\quad\delta_H(u,v)=2.
\]

**Lemma.** If \(Q(H)\) is nonbipartite, then
\[
L(H)\cap\mathcal C_{h+1}=\varnothing.
\]
If \(Q(H)\) is bipartite with \(c\) connected components, including isolated vertices, then
\[
|L(H)\cap\mathcal C_{h+1}|\le 2^c.
\]

**Proof.** Write an extension as \(G=H+x\), and let \(b(u)\in\{0,1\}\) indicate adjacency to \(x\). Then
\[
\delta_G(u,v)=\delta_H(u,v)+\mathbf1_{b(u)\ne b(v)}.
\]
If \(uv\in E(Q(H))\), membership in \(\mathcal C_{h+1}\) therefore requires \(b(u)\ne b(v)\). Thus \(b\) must be a proper binary coloring of \(Q(H)\). A nonbipartite graph has none; a bipartite graph with \(c\) components has exactly \(2^c\). Passing from labeled extensions to isomorphism classes can only decrease this count. ∎

Here is an explicit family satisfying the hypothesis.

Take a graph \(S\) such that \(S\) and every one-vertex deletion are asymmetric, with minimum degree at least \(6\). Attach three leaves \(p_1,p_2,p_3\) at three distinct vertices \(a_1,a_2,a_3\) of \(S\), obtaining \(H\).

Then \(H\in\mathcal R_{|H|}\). Indeed, after deleting at most one vertex:

- the surviving vertices of \(S\) are distinguished from the leaves by degree;
- the surviving scaffold is asymmetric and hence fixed pointwise;
- surviving attached leaves are fixed by their distinct attachment vertices;
- at most one leaf has become isolated.

But
\[
\delta_H(p_i,p_j)=2\qquad(i\ne j),
\]
so \(Q(H)\) contains a triangle. Therefore
\[
\boxed{H\in\mathcal R_h,\qquad L(H)\cap\mathcal C_{h+1}=\varnothing.}
\]

This directly contradicts Theorem 4(1), which asserts that every such intersection has size \((1-o(1))2^h\). It also invalidates the stated derivation of Theorem 4(3): the restricted fibre family includes empty fibres, and its intersection graph cannot recover all of \(D_h[\mathcal R_h]\).

The report’s typical-density assertions do not repair this. A set containing almost all vertices can still miss individual fibres completely.

For completeness, all the asymmetric scaffolds used below exist by the following elementary argument.

**Scaffold existence.** For every sufficiently large \(s\), there is an \(s\)-vertex graph \(S\) such that every deletion of at most two vertices is asymmetric and
\[
\delta(S)\ge s/3+10,\qquad \Delta(S)\le s-6.
\]

**Proof.** In \(G(q,\tfrac12)\), a permutation moving \(r\) vertices fixes at most
\[
\binom{q-r}{2}+r/2
\]
unordered pairs individually. It therefore moves at least \(r(2q-r-2)/2\) unordered pairs. Their orbits impose at least half that many independent equality constraints on edge indicators. Its probability of being an automorphism is at most
\[
2^{-r(2q-r-2)/4}\le2^{-r(q-2)/4}.
\]
There are at most \(q^r\) permutations with support \(r\). Summing over \(r\ge2\) gives an asymmetry-failure probability
\[
O(q^2 2^{-q/2}).
\]
A union bound over deletions of at most two vertices still tends to zero.

For \(B\sim\operatorname{Bin}(s-1,\tfrac12)\),
\[
\Pr(B\le s/3+10)
\le 2^{s/3+10}\mathbb E(2^{-B})
=2^{s/3+10}(3/4)^{s-1},
\]
which decays exponentially. The probability of degree greater than \(s-6\) is \(O(s^4 2^{-s})\). A union bound over vertices completes the proof. ∎

2. **Even the first distance layer is not separated by its exact neighborhood in the core.**

This is a separate obstruction: it concerns propagation from individually fixed core vertices, rather than the existence of core-supported fibres.

Choose a scaffold \(S\) as above and \(a\in V(S)\). Let:

- \(G_-\) be \(S\) with two leaves \(p,q\), both attached to \(a\);
- \(G_+\) be \(G_-\) with the additional edge \(pq\);
- \(K=S+\) one leaf attached to \(a\).

Thus \(p,q\) are false twins in \(G_-\) and true twins in \(G_+\).

**Lemma.** For all sufficiently large scaffold sizes,
\[
N_{D_n}(G_-)\cap\mathcal C_n
=
N_{D_n}(G_+)\cap\mathcal C_n
=
L(K)\cap\mathcal C_n\ne\varnothing,
\]
but \(G_-\) and \(G_+\) are not twins in \(D_n\).

**Proof.** Deleting \(p\) or \(q\) from either graph gives \(K\), which is asymmetric. Every other card retains the interchangeable pair \(p,q\), so is symmetric.

Every card of a member of \(\mathcal C_n\) is asymmetric. Hence a core vertex can share a card with either \(G_-\) or \(G_+\) only through \(K\). This proves the equality of neighborhoods.

To prove nonemptiness, form \(X\) from \(K\) by adding a universal vertex \(x\). After deleting at most two vertices:

- if \(x\) survives, it is the unique highest-degree vertex;
- if the leaf survives, it has degree at most \(2\);
- surviving scaffold vertices have degree greater than \(2\);
- the surviving induced scaffold is asymmetric.

These degree distinctions and scaffold rigidity fix every surviving vertex. Thus \(X\in\mathcal C_n\), and \(X\) contains \(K\).

Finally, let \(Y=S+2K_1\). Deleting \(a\) from \(Y\) and from \(G_-\) gives the same graph \(S-a+2K_1\), so \(Y\sim G_-\). Every card of \(Y\) contains an isolated vertex, whereas no card of \(G_+\) does. Hence \(Y\not\sim G_+\). Therefore \(G_-,G_+\) are not \(D_n\)-twins. ∎

In particular, both graphs have distance exactly one from the core, yet belong to distinct twin classes and have identical core-neighborhood profiles.

This disproves the proposed blanket assertion:

> Every vertex in the next distance layer is uniquely determined, modulo twins, by its neighbors in the already-fixed core.

It does **not** disprove propagation using degrees, additional vertices fixed within that layer, higher-order configurations, or full fibre-intersection data. In particular, equality of intersection **nonemptiness** is weaker than equality of intersection cardinalities or configurations.

3. **Ordinary symmetry and twin-class size do not measure the propagation depth.**

The preceding examples admit a stronger quantitative version.

**Theorem.** For every sufficiently large power of two \(t\), there exists a graph \(H_t\) on \(4t\) vertices such that:

\[
H_t\in\mathcal R_{4t},\qquad
d_{D_{4t}}(H_t,\mathcal C_{4t})=\log_2 t.
\]

Thus \(H_t\) is asymmetric, has no graph twins, and every one-vertex deletion is asymmetric, yet its distance from the core grows logarithmically.

First, the useful general metric identity is
\[
\boxed{d_{D_n}(G,H)=n-\operatorname{mcs}(G,H),}
\]
where \(\operatorname{mcs}\) is the largest order of a common induced subgraph.

**Proof of the metric identity.** A common induced subgraph on \(n-k\) vertices can be retained while the other \(k\) vertices are replaced one at a time, giving a walk of length at most \(k\). Conversely, align successive representatives along their common \((n-1)\)-vertex subgraphs in a path of length \(k\). At most \(k\) original vertices are removed. The surviving original vertices retain all their mutual adjacencies and give a common induced subgraph of order at least \(n-k\). ∎

**Construction and lower bound.** Take a scaffold \(S\) on \(3t\) vertices with minimum degree at least \(t+10\), and attach \(t\) leaves at distinct scaffold vertices. Call the result \(H_t\). The argument in item 1 shows \(H_t\in\mathcal R_{4t}\).

Suppose \(G\in\mathcal C_{4t}\) is at distance \(j\) from \(H_t\). By the metric identity, realize \(G\) by retaining \(H_t-U\), where \(|U|=j\), and adding \(j\) new vertices.

The \(t\) leaf–anchor pairs are disjoint, so at least \(t-j\) pairs survive intact. Each surviving leaf receives a binary adjacency word of length \(j\) recording its neighbors among the new vertices.

Two intact leaves with the same word have exactly their two anchors as distinguishing vertices. Deleting those anchors leaves a transposition, contrary to \(G\in\mathcal C_{4t}\). Therefore
\[
t-j\le2^j.
\]
If \(t=2^k\) and \(j\le k-1\), this inequality fails for sufficiently large \(t\). Hence the distance is at least \(k\).

**Matching upper bound.** Remove \(k=\log_2t\) leaves and replace them with \(k\) marker vertices inducing a graph \(M\) whose deletions of at most two vertices are asymmetric.

Give the remaining \(L=t-k\) leaves distinct binary words of length \(k\), and join them to the markers according to these words. Choose the words in complementary pairs, with one additional word if necessary. Every coordinate then occurs in either \(\lfloor L/2\rfloor\) or \(\lceil L/2\rceil\) words. Add no scaffold–marker edges.

After deleting at most two vertices, the three kinds of surviving vertices remain distinguished by degree:

- leaves have degree at most \(k+1\);
- markers have degree at least \(\lfloor L/2\rfloor-2>k+1\) and at most \(t-1\);
- scaffold vertices have degree at least \(t+8\).

The surviving scaffold and marker graph are each asymmetric, so both are fixed pointwise. A leaf with a surviving anchor is then fixed by that anchor. At most two leaves have lost their anchors. If there are two, both deletions were anchors, so all markers survive and their distinct words distinguish them. If there is one, it is the unique unanchored leaf.

Thus every deletion of at most two vertices is asymmetric. The resulting graph belongs to \(\mathcal C_{4t}\) and is at distance at most \(k\). ∎

This settles an important diagnostic: **a stratification by automorphism-group size or largest ordinary twin class alone cannot describe the distance to this core.** The relevant extra structure includes pairs that become twins after a small deletion.

There is also a stronger necessary coding bound for the user’s original large-twin-class examples. If \(H\) has a twin class of size \(t\), and a core graph is obtained at distance \(j\), at least \(t-j\) members survive. Their length-\(j\) adjacency words must have pairwise Hamming distance at least \(3\). Disjoint radius-one Hamming balls therefore give
\[
(t-j)(j+1)\le2^j.
\]
In particular,
\[
d(H,\mathcal C_n)\ge
\log_2t+\log_2\log_2t-O(1).
\]
This is a necessary bound, not a matching construction for every \(H\).

4. **Piece A can bypass the faulty core theorem—and its sharp conjectured exponent is unnecessary for that purpose.**

Define
\[
M(m)=
\max_{\Gamma\le S_m,\ A,B\subseteq[m]}
|\Gamma_A\backslash\Gamma/\Gamma_B|,
\]
with setwise stabilizers.

A sufficient hypothesis for recovering **all asymmetric fibres globally** is merely
\[
\boxed{M(m)=o(2^m/m^4).}
\]
The proposed \(2^{m-\Omega(m/\log m)}\) bound is considerably stronger.

Here is the complete conditional reduction. Put \(h=n-1\).

**Intersection bound.** For distinct \(h\)-vertex graphs \(H,H'\),
\[
|L(H)\cap L(H')|\le 2h^2M(h-1).
\]

**Proof.** Choose deleted vertices \(v\in H,w\in H'\) and identify their common card with \(K\). Write \(A,B\subseteq V(K)\) for the neighborhoods of the two deleted vertices. Gluing isomorphisms, modulo automorphisms fixing the respective extension vertices, are parametrized by
\[
\operatorname{Aut}(K)_A\backslash
\operatorname{Aut}(K)/
\operatorname{Aut}(K)_B.
\]
There are two choices for the edge between the new vertices. Forgetting the distinguished vertices can identify gluings but cannot increase their number. Sum over at most \(h^2\) pairs \(v,w\). ∎

**Large asymmetric fibres.** If \(H\) is asymmetric, then
\[
|L(H)|\ge 2^h-2h^2M(h-1).
\]

**Proof.** Consider its \(2^h\) labeled extensions \(H+x\). Call an extension bad if deleting some old vertex \(v\) also gives \(H\).

An isomorphism \(H\to(H+x)-v\) sends some \(w\in H\) to \(x\), and restricts to an isomorphism
\[
H-w\longrightarrow H-v.
\]
For fixed \(v,w\), there are at most \(|\operatorname{Aut}(H-v)|\) such restrictions, each determining the extension neighborhood except for the bit \(xv\).

Let \(A=N_H(v)\subseteq V(H-v)\). Its stabilizer in \(\Gamma=\operatorname{Aut}(H-v)\) is trivial: any such stabilizer element extends to an automorphism of \(H\) fixing \(v\). Consequently
\[
|\operatorname{Aut}(H-v)|
=|\Gamma_A\backslash\Gamma/\Gamma_A|
\le M(h-1).
\]
There are therefore at most \(2h^2M(h-1)\) bad extensions.

Two good extensions can be isomorphic only by mapping their unique \(H\)-deletion vertex to each other. The restriction is an automorphism of \(H\), hence the identity. Their neighborhoods must agree. Thus all good extensions give distinct unrooted graphs. ∎

**Non-fibre clique bound.** If a clique \(C\) is not contained in any fibre, then
\[
|C|\le2n^2h^2M(h-1).
\]

**Proof.** Choose \(G_0\in C\). Its at most \(n\) card fibres cover \(C\). For each such fibre \(L(H)\), choose \(G_H\in C\setminus L(H)\). The at most \(n\) card fibres of \(G_H\), all different from \(L(H)\), cover \(C\cap L(H)\). Apply the intersection bound and sum. ∎

Under the displayed hypothesis on \(M\), these three bounds imply:

- every asymmetric fibre has size \((1-o(1))2^h\);
- every symmetric fibre has size at most \(\tfrac34 2^h\), by the report’s valid Burnside argument;
- every non-fibre clique has size \(o(2^h)\).

Hence, for sufficiently large \(n\),
\[
\boxed{\text{maximal cliques of size }>\tfrac78\,2^h
\text{ are exactly the asymmetric fibres}.}
\]

This gives an intrinsic, ambient-automorphism-invariant family. It requires neither the invariance of \(\mathcal C_n\) nor the false uniform core-extension statement.

**Remaining gap:** I have not proved the required universal bound on \(M(m)\), even in this weaker form. The elementary orbit-size bound only gives
\[
M(m)\le\binom m{\lfloor m/2\rfloor},
\]
which does not supply the needed polynomial saving.

5. **Theorem 5’s lower-bound construction can be repaired completely.**

As written, assigning *all* \(2^r\) patterns once makes the two assignments lie in the same \(S_t\)-orbit. Merely choosing different orderings does not produce different \(H_1,H_2\).

Use instead
\[
t=2^r-1,\qquad m=rt.
\]
Let \(F_r\) be the asymmetric tree consisting of one degree-three vertex with three arms of lengths \(1,2,r-4\), for \(r\ge7\). Set \(K=tF_r\).

Add one vertex \(a\), assigning to the components every subset of \(V(F_r)\) except the empty subset. This gives \(H_A\). Separately add \(b\), assigning every subset except the full subset, giving \(H_B\).

**Claim.**
\[
H_A\not\cong H_B,\qquad
\operatorname{Aut}(H_A)=\operatorname{Aut}(H_B)=1,\qquad
|L(H_A)\cap L(H_B)|\ge2t!.
\]

**Proof.** The added vertices have respective degrees
\[
d_A=r2^{r-1},\qquad d_B=r2^{r-1}-r.
\]
They are uniquely recognizable by degree; old vertices have degree at most \(4\). Once the added vertex is fixed, the asymmetric components and their distinct attachment patterns forbid any nonidentity automorphism. The two graphs have different edge counts.

Now place both added vertices over \(K\). Fix the assignment of \(a\)-patterns and vary the bijection assigning the \(b\)-patterns to those components. There are \(t!\) choices.

In the resulting graphs, old vertices have degree at most \(5\), while \(a,b\) are recognizable individually by their distinct high degrees. An isomorphism must fix both, permute the components of \(K\), and preserve both pattern assignments. The unique \(a\)-patterns force the component permutation, after which the \(b\)-assignment is determined. Thus the \(t!\) choices are nonisomorphic. The two choices for \(ab\) have different edge counts and double the total. ∎

Stirling’s formula gives the precise convenient expression
\[
\log_2(2t!)
=m-(\log_2e)\frac m r+O(\log m),
\]
and therefore
\[
|L(H_A)\cap L(H_B)|
\ge2^{m-\Theta(m/\log m)}.
\]

The report’s replacement of \(r\) by \(\log_2m\) with only an \(O(\log m)\) error is not valid: \(r=\log_2m-\log_2r+o(1)\). The coarser \(m-\Theta(m/\log m)\) conclusion is valid.

6. **What remains necessary for Piece B and the quotient target.**

The strongest route now visible is:

- prove a sufficiently strong double-coset bound;
- recover every asymmetric fibre globally using item 4;
- propagate from that larger intrinsic family using information stronger than intersection nonemptiness.

This still faces several distinct gates.

**First, identifying a family is not fixing its members.** One must determine the induced action on the recovered asymmetric-fibre family. The report does not establish that this action is only identity or complementation.

**Second, one-step intersection profiles can vanish on large regions.** For example, an \(h\)-vertex graph with a twin class of size at least four has no asymmetric neighbor in \(D_h\): deleting one vertex leaves at least three members of the class, and adding one vertex splits them into at most two classes, leaving a twin pair. By fibre-intersection duality, its fibre has empty intersection with every asymmetric fibre.

Thus even the repaired Piece A does not immediately reach every fibre.

**Third, the first-layer example above rules out a simple neighborhood-profile uniqueness lemma.** A stronger proposal must explicitly retain intersection cardinalities, configurations, or interactions among still-unfixed fibres. I have not proved uniqueness for those stronger signatures, nor found a counterexample to it.

**Fourth, the unweighted twin quotient needs its own argument.** If \(Q=D_n/\mathrm{twins}\), with true-twin class size \(w(q)\), then
\[
\operatorname{Aut}(D_n)\longrightarrow
\operatorname{Aut}(Q,w)
\]
is surjective, with kernel the product of symmetric groups on the twin classes. Indeed, quotient automorphisms preserving class sizes lift by arbitrary class bijections; adjacency is uniform between classes.

But \(\operatorname{Aut}(Q,w)\) can be smaller than \(\operatorname{Aut}(Q)\). Consequently a proof about full-graph automorphisms does not automatically establish the requested **unweighted** quotient theorem. One must prove weight invariance or work directly in the quotient. Likewise, equal set-decks imply true twins, but the reverse implication has not been established by the report.

7. **Closeout: what is settled, and the highest-EV next move.**

The explicit **ej + tt** pass changes the diagnosis:

- **Settled:** Theorem 4’s uniform core-fibre assertion is false—even emptiness occurs.
- **Settled:** Exact core-neighborhood profiles fail to separate distinct twin classes already at distance one.
- **Settled:** Logarithmic core distance occurs among graphs that are themselves asymmetric and remain asymmetric after every single deletion.
- **Settled:** Piece A can recover all asymmetric fibres without the core theorem; a polynomial saving beyond \(m^{-4}\) suffices.
- **Open:** The universal double-coset estimate, the action on asymmetric fibres, stronger symmetric-fibre signatures, and unweighted-quotient control.
- **No obstruction to the target automorphism theorem has been established.**

My highest-EV choice is to repair the foundation and attack the **weaker** group bound alongside exact fibre-intersection signatures. Continuing a propagation proof that assumes every rigidly asymmetric fibre meets the core would be working from a false premise.

**Vibe:** substantial structural progress; the target remains open, and the old “only Piece B remains” picture is too optimistic.

go C1278 continuation repair core theorem and attack global fibre recovery