# Referee Report: *Reconstructing Projective Frames from Their Continuation Graphs*

## 1. Summary and contribution

The manuscript studies the *continuation graph* $G_K$ associated with a $k$-arc $K$ in a projective plane: vertices are the points outside $K$ that can be individually adjoined to $K$ without creating a collinear triple, and two vertices are adjacent when they cannot be adjoined together (equivalently, when the line joining them meets $K$ in a unique point). The graph forgets both the ambient projective incidence and which point of $K$ witnesses each edge.

The paper's main results (Theorem~\ref{thm:main} and Corollary~\ref{cor:reconstruction}) settle the reconstruction and automorphism-extension problem for four-point arcs (projective frames) in $\PG(2,F)$ over every field $F$ with $|F|\ge 9$, finite or infinite:
1. Every graph automorphism of $G_K$ extends uniquely to a semilinear collineation stabilizing $K$, yielding $\Aut(G_K)=\Stab_{\PGammaL(3,F)}(K)\cong S_4\times\Aut(F)$ as permutation groups on the legal continuation set.
2. Any graph isomorphism $f:G_K\to G_J$ between frame continuation graphs over $F$ ($|F|\ge 9$) and an arbitrary field $F'$ forces $F\cong F'$ and is induced by a unique semilinear bijection $\PG(2,F)\to\PG(2,F')$ carrying $K$ to $J$.

The proof is completely computation-free and field-general in the stable range $|F|\ge 9$. It proceeds in two clean stages:
- **Geometric recovery:** A frame-specific bound of $5$ on cliques not contained in a tangent trace (Lemma~\ref{lem:frame-clique}, sharp at $\F_7$) recovers all tangent traces as maximal cliques of size $>5$ (Corollary~\ref{cor:frame-traces}). Edge closures in the disjointness graph of traces then recover the four centre classes (Lemma~\ref{lem:centre-seeds}).
- **Algebraic recovery:** In four-coordinate normal form $(x,y,x/y,(x-1)/(y-1))$ (Proposition~\ref{prop:normal}), a class-preserving isomorphism induces four bijections $D_F\to D_{F'}$ compatible with both $x/y$ and $(x-1)/(y-1)$. Two elementary, characteristic-free and finiteness-free lemmas (Lemmas~\ref{lem:isotopy} and~\ref{lem:frobenius}) force all four bijections to be restrictions of a single field isomorphism $F\to F'$.

Around this core, the manuscript provides:
- a coding-theoretic reformulation showing unique Hamming-space isometry extension for a non-MDS length-$4$ code over $Q=q-2$ symbols (Corollary~\ref{cor:code-extension});
- general $k$-arc recovery bounds in arbitrary finite projective planes (Section~\ref{sec:general-recovery}) and obstructions showing why $k\le 3$ does not yield uniform semilinear rigidity (Section~\ref{sec:obstructions});
- an effective deterministic recognition algorithm over a supplied finite field $\F_q$ ($q\ge 9$) using $O(n^2)$ adjacency queries and field operations, optimal in the adjacency-query model, outputting an independently verifiable coordinate certificate (Theorem~\ref{thm:recognition});
- an exact computational census of the finite boundary $q\in\{5,7,8\}$ (cross-checked at $q=9,11$) establishing rigidity at $q=7$ and identifying the exact obstruction at $q=5,8$—two resolutions into four parallel classes exchanged by an index-$2$ extension, with $\Aut(G_K)\cong S_4\times C_2$ at $q=5$ and $S_4\times S_3$ at $q=8$ (Proposition~\ref{prop:boundary}, Corollary~\ref{cor:exceptional-groups}).

---

## 2. Significance and scope

This is an appealing, self-contained contribution at the intersection of finite geometry, algebraic graph theory, and coding theory. Its main strengths are:
- **Sharpness and generality:** The bound $|F|\ge 9$ is the exact uniform threshold for the computation-free proof, and together with the boundary census it classifies semilinear rigidity for projective frames over *all* fields with $|F|\ge 5$ (rigidity holds everywhere except $\F_5$ and $\F_8$). Removing finiteness and cyclicity of $F^\times$ from the algebraic stage elevates the result well beyond finite-field counting.
- **Improved geometric bound:** The five-clique bound (Lemma~\ref{lem:frame-clique}) improves substantially on generic linear-hypergraph bounds (which give $9$ via \cite{FHMW} or $14$ via \cite{BGMS}) and is proved by an elementary affine coordinate argument that works uniformly across all characteristics, including characteristics $2$ and $3$.
- **Algorithmic and structural completeness:** Making the proof constructive with an optimal $O(n^2)$-query recognizer and an independently checkable coordinate certificate, while cleanly isolating the computer-assisted boundary at $q=7$ from the written proof for $|F|\ge 9$, makes the paper unusually thorough.

The scope is clearly delineated (four-point frames in Desarguesian planes, with honest discussion of larger arcs and the stronger simplicial complex $\Delta_K$ in Section~\ref{sec:remarks}). The results are of genuine interest to researchers in finite geometry and algebraic combinatorics.

---

## 3. Correctness (statement by statement)

Overall, the mathematical arguments are sound. In particular, the field-general proofs of Theorem~\ref{thm:main}, Corollary~\ref{cor:reconstruction}, Proposition~\ref{prop:normal}, Lemmas~\ref{lem:frame-clique}, \ref{lem:centre-seeds}, \ref{lem:isotopy}, and~\ref{lem:frobenius}, and Corollary~\ref{cor:frame-traces} genuinely avoid hidden uses of finiteness, counting, cyclicity of $F^\times$, or characteristic restrictions. Below is a statement-by-statement audit; every error, minor gap, or imprecision is located by label with a concrete fix.

- **Section~\ref{sec:def} and Proposition~\ref{prop:intersection} (`prop:intersection`):**
  *Correct.* The proof uses only incidence axioms and holds over arbitrary projective planes (finite or infinite). However, Section~\ref{sec:def} opens by fixing a *finite* projective plane of order $q$ and defining $\Sigma_t$ as "the $q+2-k$ tangent lines through $t$", and only afterwards states that the definitions and Proposition~\ref{prop:intersection} apply verbatim to $\PG(2,F)$ over arbitrary $F$.
  *Fix:* Define $V_K$, $G_K$, $\Sigma_t$, and Proposition~\ref{prop:intersection} directly for an arbitrary projective plane $\Pi$, noting $|\Sigma_t|=q+2-k$ when $\Pi$ is finite of order $q$.

- **Proposition~\ref{prop:normal} (`prop:normal`):**
  *Correct* for every field $F$ (finite or infinite, arbitrary characteristic, including $|F|\in\{2,3\}$ where $\Omega_F=\emptyset$). The four coordinates lie in $D_F=F\setminus\{0,1\}$ and parametrize the four tangent pencils.
  *Minor fix:* In the statement, "agree in one coordinate" is equivalent to "agree in at least one (hence, by Proposition~\ref{prop:intersection}, exactly one) coordinate"; citing Proposition~\ref{prop:intersection} in the proof makes this immediate.

- **Lemma~\ref{lem:frame-clique} (`lem:frame-clique`):**
  *Correct* over every field $F$. Checked carefully for infinite cliques (pigeonhole on a $6$-element subset or partition of a set of size $\ge 5$ into $4$ parts), characteristic $2$ (the transposition candidate $r+s-P$ satisfies $Q-r=s-P=-(P-s)$ in all characteristics, and $b-a=0$ requires no division by $2$), and characteristics $2$ and $3$ (solving the $3$-cycle equations gives $j=a$, $h=c=1-a-b$, and $ab+bc+ca=0$ with no divisions; $\det(R-P,S-P)=(a+b+c)^2-3(ab+bc+ca)=1\ne 0$ in all characteristics). The sharpness witness over $\F_7$ was checked directly: all five words and all ten pairwise agreements are correct, and no coordinate is constant.

- **Corollary~\ref{cor:frame-traces} (`cor:frame-traces`):**
  *Correct* for all finite and infinite fields with $|F|\ge 9$.
  *Minor fix:* In the proof ("It also makes each full trace maximal, since adjoining an outside vertex would contradict the same bound"), add the half-sentence observation that $B_\ell\cup\{v\}$ (for $v\notin B_\ell$) cannot lie in *any* tangent trace because $|B_\ell|\ge 6\ge 2$ uniquely determines the line $\ell$, so $B_\ell\cup\{v\}$ contradicts Lemma~\ref{lem:frame-clique}.

- **Lemma~\ref{lem:centre-seeds} (`lem:centre-seeds`):**
  *Correct* for all finite and infinite fields with $|F|\ge 9$. The secant-intersection argument uses only projective incidence, and the mixed-clique bound $\le 4$ holds regardless of whether $D_K$ is finite or infinite.
  *Minor fix:* Explicitly define the *closure* of an edge $AB$ of $D_K$ as $\{A,B\}\cup(N_{D_K}(A)\cap N_{D_K}(B))$ in the statement before referring to "The closures of edges of $D_K$".

- **Lemma~\ref{lem:isotopy} (`lem:isotopy`):**
  *Correct* for any two fields $F,F'$ with $|F|\ge 5$. Neither finiteness nor cyclicity is used: $|F^\times|\ge 4$ suffices to choose $y$ avoiding at most three elements, and $AD'=D'$ determines $A=1$ by set complementation in $F'^\times$ even when $F'$ is infinite.

- **Lemma~\ref{lem:frobenius} (`lem:frobenius`):**
  *Correct* for any two fields $F,F'$ with $|F|\ge 5$. The proof of $\lambda(-1)=-1$ via order-$2$ elements cleanly handles both $\operatorname{char}\ne 2$ and $\operatorname{char}=2$; the substitution $w=-z/(1-z)\in D$ and the additivity deduction work in every characteristic and for infinite fields.
  *Typo (line 583):* "which is nonzero because $\lambda(z)\in D$" should read "$\lambda(z)\in D'$".

- **Theorem~\ref{thm:main} (`thm:main`):**
  *Correct* for all fields $F$ with $|F|\ge 9$. Every step (trace recovery, centre-class recovery, sharp transitivity of $\PGL(3,F)$ on ordered frames, prime-field matrices for the normalized $S_4$ commuting with $\Aut(F)$, and faithfulness on $V_K$) holds over arbitrary fields.

- **Corollary~\ref{cor:reconstruction} (`cor:reconstruction`):**
  *Correct* for $|F|\ge 9$ and arbitrary $F'$. The cardinality check cleanly separates finite from infinite fields and forces $q'=q\ge 9$ in the finite case; uniqueness follows from faithfulness in Theorem~\ref{thm:main}.

- **Corollary~\ref{cor:code-extension} (`cor:code-extension`):**
  *Correct* for finite $q=p^e\ge 9$. The explicit word formulas for $s_1,s_2,s_3$ were verified directly against the point maps $(x,y)\mapsto(y,x)$, $(x/y,1/y)$, $(1-x,1-y)$ and the frame ordering in Proposition~\ref{prop:normal}. (One may optionally note that the isometry-extension isomorphism also holds over any field $F$ with $|F|\ge 9$, replacing $C_e$ by $\Aut(F)$ and omitting the finite cardinality $Q(Q-1)$.)

- **Remark~\ref{rem:small-order} (`rem:small-order`):**
  *Correct.*

- **Lemma~\ref{lem:clique} (`lem:clique`):**
  *Correct* (and in fact valid in arbitrary projective planes, finite or infinite).

- **Theorem~\ref{thm:traces} (`thm:traces`):**
  *Correct* for $k\ge 2$, but the hypothesis $k\ge 2$ is omitted from the statement even though the proof invokes Lemma~\ref{lem:clique} (which assumes $k\ge 2$). (The statement also holds trivially for $k=1$, but fails to make sense for $k=0$.)
  *Fix:* Add "Assume $k\ge 2$." to Theorem~\ref{thm:traces}.

- **Theorem~\ref{thm:centres} (`thm:centres`) and the threshold table (lines 811–817):**
  *Theorem~\ref{thm:centres} is correct* (again, adding $k\ge 2$ makes it self-contained; note $c=\binom{k-2}{2}=0$ works for $k=2,3$).
  *Error in the threshold table (line 815):* The text introduces the table as "the resulting sufficient integer thresholds", but the entry for $k=3$ is given as $q=7$. For $k=3$, inequality~\eqref{eq:trace-threshold} is $q-\binom{2}{2}>3(1)+1$, i.e., $q>5$, while $T>kc$ is $q-1>0$. Thus the smallest sufficient *integer* threshold is $q=6$, not $q=7$ (the entries $13, 23, 41, 127$ for $k=4,5,6,8$ are exact integer thresholds). Presumably $7$ was written because no projective plane of order $6$ exists.
  *Fix:* Either change the $k=3$ entry to $6$ (with a parenthetical note that the smallest plane order is $7$), or reword the caption to "smallest projective plane orders satisfying both inequalities".

- **Proposition~\ref{prop:one-point} (`prop:one-point`), Theorem~\ref{thm:rook} (`thm:rook`), and Theorem~\ref{thm:triangle} (`thm:triangle`):**
  *All correct.* The group-order ratios in the discussion of Theorem~\ref{thm:rook} and the inversion check for $q\ge 5$ after Theorem~\ref{thm:triangle} were verified and hold cleanly.

- **Lemma~\ref{lem:seeds} (`lem:seeds`):**
  *Correct.*
  *Minor fix:* Explicitly state "in $\PG(2,q)$" in the lemma statement so it is self-contained (matching Lemma~\ref{lem:local-trace}).

- **Lemma~\ref{lem:local-trace} (`lem:local-trace`):**
  *Correct.* The upper bound $1+1+2+2=6$ for $u\in B_1\setminus\{v\}, w\in B_2\setminus\{v\}$ and the lower bound $q-6\ge 7$ for $u,w\in B_1\setminus\{v\}$ ($q\ge 13$) are exact.

- **Theorem~\ref{thm:recognition} (`thm:recognition`):**
  *Correct.* Soundness is guaranteed unconditionally by the final pairwise check; completeness, the $O(n^2)$ query and field-operation complexity (in fact $O(n^2)$ total RAM time on arbitrary inputs passing the preliminary checks), and the $\binom{n}{2}$ deterministic query lower bound are all valid.
  *Minor gap to tighten (lines 1039–1045):* For $q\ge 13$, the disjointness graph is formed on the *recovered* traces (which may omit up to one trace per centre class), i.e., on an induced subgraph $D'$ of $D_K$, whereas Lemma~\ref{lem:centre-seeds} is stated for the full graph $D_K$. It is immediate that the closure formula on $D'$ still recovers $\mathcal P\cap V(D')$ (size $\ge q-3\ge 6>4$) and that any mixed clique in $D'$ is also a mixed clique in $D_K$ (size $\le 4$), so the conclusion is completely valid—just add one sentence making this induced-subgraph step explicit.

- **Proposition~\ref{prop:size} (`prop:size`):**
  *Correct.*
  *Minor fix:* Explicitly state "in $\PG(2,q)$" in the proposition statement.

- **Proposition~\ref{prop:boundary} (`prop:boundary`):**
  *Correct.* The $q=5$ row ($|V|=6$, $|\Aut|=48$, $b=12$, $a=8$, $r=2$) and the explicit nonambient involution on $K_6\setminus 3K_2$ were verified by hand; the $q=9,11$ counts follow analytically as noted on lines 1289–1292; the orbit–stabilizer upper bound $|\Aut(G_K)|\le 24er$ via Lemma~\ref{lem:frobenius} (valid for all $q\ge 5$) is a particularly clean feature, reducing dependence on `nauty` to an independent cross-check. The trust boundary of the computational census is stated transparently.

- **Corollary~\ref{cor:exceptional-groups} (`cor:exceptional-groups`):**
  *Correct.*
  *Minor fix:* At line 1264, note in half a sentence that $z=s\tau\ne 1$ because $s\in H$ stabilizes the geometric resolution whereas $\tau$ exchanges the two resolutions.

- **Section~\ref{sec:remarks} (Configuration-space remarks and open problems):**
  *Correct,* with two minor points:
  1. Line 1313 writes $M_{0,5}(\F_q)$ and line 1320 writes "the finite rational point set"; this is a leftover from the finite-$q$ framing and should be $M_{0,5}(F)$ and "the rational point set" to match Proposition~\ref{prop:normal} and Theorem~\ref{thm:main}.
  2. In Problem~\ref{prob:list-recognition} (line 1368), verifying a coordinate certificate in $O(n^{3/2})$ time from adjacency lists also requires checking that the adjacency-list input represents a simple graph (no loops, no duplicate edges, symmetry), which is itself $O(n^{3/2})$ by standard radix/bucket checks.

---

## 4. Exposition and organization

The manuscript is very well written: concise, clearly motivated, and easy to follow. The two-stage roadmap in the introduction, the concrete $\F_{13}$ example, the boxed summary of the recognition algorithm, and the explicit small-field examples ($q=5,7,8$) make the structure transparent. The separation between the computation-free stable-range proofs ($|F|\ge 9$) and the computer-assisted boundary ($q=7$, plus the structure of $q=5,8$) is exemplary, and the reproducibility appendix is unusually clear about its trust boundaries.

The main organizational blemish is the transition from finite to arbitrary fields in Section~\ref{sec:def}: introducing the basic definitions first for a finite plane of order $q$ and then retroactively extending them to $\PG(2,F)$ over arbitrary $F$ feels slightly stitched on, whereas the rest of Sections~\ref{sec:def}--\ref{sec:frame} is written natively for arbitrary fields. Restructuring the first two paragraphs of Section~\ref{sec:def} to lead with an arbitrary projective plane will make the field-general architecture seamless.

---

## 5. Major comments

There are no major mathematical flaws or gaps in the proofs. All core results (Theorem~\ref{thm:main}, Corollary~\ref{cor:reconstruction}, Theorem~\ref{thm:recognition}, and the boundary classification) stand as proved. The points in Section~\ref{sec:correctness} (fixing the $k=3$ entry in the threshold table, tightening the induced-subgraph reference to Lemma~\ref{lem:centre-seeds} in Theorem~\ref{thm:recognition}, reorganizing Section~\ref{sec:def} to lead with arbitrary projective planes, and correcting the small typos/hypotheses listed below) are all minor and straightforward to address.

---

## 6. Minor comments

1. **Section~\ref{sec:def} (lines 246–272):** Define $V_K$, $G_K$, $\Sigma_t$, and Proposition~\ref{prop:intersection} for an arbitrary projective plane $\Pi$ first, and specialize $|\Sigma_t|=q+2-k$ when $\Pi$ is finite of order $q$.
2. **Proposition~\ref{prop:normal} (lines 331–342):** Cite Proposition~\ref{prop:intersection} (or note directly) that distinct images agree in at most one coordinate, so "at least one" and "exactly one" coincide.
3. **Corollary~\ref{cor:frame-traces} (lines 433–434):** Add that $B_\ell\cup\{v\}$ ($v\notin B_\ell$) cannot lie in any tangent trace because $|B_\ell|\ge 6\ge 2$ uniquely determines $\ell$.
4. **Lemma~\ref{lem:centre-seeds} (lines 448–453):** Define the *closure* of an edge $AB$ of $D_K$ explicitly as $\{A,B\}\cup(N_{D_K}(A)\cap N_{D_K}(B))$ before using the term in the next sentence.
5. **Lemma~\ref{lem:frobenius} (line 583):** Change `$\lambda(z)\in D$` to `$\lambda(z)\in D'$`.
6. **Corollary~\ref{cor:code-extension} (lines 650–664):** Consider adding a one-sentence remark that the isometry-extension isomorphism also holds over any field $F$ with $|F|\ge 9$ (with $\Aut(F)$ in place of $C_e$).
7. **Theorems~\ref{thm:traces} and~\ref{thm:centres} (lines 751, 779):** Explicitly include the hypothesis $k\ge 2$ in the statements.
8. **Section~\ref{sec:general-recovery}, threshold table (line 815):** For $k=3$, the integer threshold from $q-\binom{2}{2}>3(1)+1$ is $q=6$, not $q=7$. Either replace $7$ by $6$ (noting that $7$ is the smallest projective plane order) or reword the preceding sentence to refer to smallest projective plane orders.
9. **Lemma~\ref{lem:seeds} (line 922) and Proposition~\ref{prop:size} (line 1140):** Explicitly specify "in $\PG(2,q)$" so each statement is self-contained.
10. **Theorem~\ref{thm:recognition} (lines 985–989, 1112–1129):** Note that the total RAM time (not only adjacency queries and field operations) is $O(n^2)$, and that certificate verification uses only $O(n)$ field operations alongside $O(n^2)$ adjacency queries and comparisons.
11. **Theorem~\ref{thm:recognition} (lines 1039–1045):** Add one sentence explicitly noting that for $q\ge 13$ the disjointness graph is an induced subgraph of $D_K$ missing at most one trace per centre class, so Lemma~\ref{lem:centre-seeds} still ensures that each class's recovered part is an edge closure of size $\ge q-3>4$ while every mixed clique has size $\le 4$.
12. **Corollary~\ref{cor:exceptional-groups} (line 1264):** Briefly explain why $z=s\tau\ne 1$ (since $s$ is ambient and $\tau$ is not).
13. **Section~\ref{sec:remarks} (lines 1313, 1320):** Replace $M_{0,5}(\F_q)$ by $M_{0,5}(F)$ and "the finite rational point set" by "the rational point set" to match the field-general scope of Theorem~\ref{thm:main}.
14. **Problem~\ref{prob:list-recognition} (line 1368):** Mention checking simplicity of the adjacency-list representation (no loops, no duplicate edges, symmetry) alongside injectivity and $4(q-4)$-regularity.

---

## 7. Editorial recommendation

**Recommendation: Minor revision.**

The paper proves a clean, sharp, field-general reconstruction and rigidity theorem for projective frames from their continuation graphs, complements it with an optimal deterministic recognition algorithm and a transparent computational resolution of the finite boundary, and is written to a high standard. Every proof has been checked and is mathematically sound, with no hidden finiteness, cyclicity, or characteristic gaps in the field-general arguments. Once the minor corrections and clarifications listed in Sections 3 and 6 (notably the $k=3$ table entry, the $\lambda(z)\in D'$ typo, the Section~\ref{sec:def} framing, and the small tightening points in Theorems~\ref{thm:traces} and~\ref{thm:recognition}) are incorporated, the manuscript will be ready for acceptance.
