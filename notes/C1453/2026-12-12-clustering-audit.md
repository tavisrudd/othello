# C1453 · Clustering comparison · 12 December 2026 · Private

**0 of 9 external works read at full text.** Eight partial reads and one abstract/metadata only.
The closest algorithmic comparison combines size-constrained interval clustering [1] with
one-exact approximation [2]. The closest complexity analogy is identical-machine scheduling
[7]. The key extra step in the width result is recovering an exact subset witness from a
near-optimal partition, even when the algorithm never reports its objective value.
This comparison makes no priority judgment.

Internal targets read in full on this date, outside the count, are
`2026-12-12-certified-clustering.md` §§1–4 and `2026-12-12-width-gap.md` §§1–4.
The scope is their partition optimization under certified squared distortion.
It excludes the analytic error estimates, recurrence identities and concentration literature.

## Comparison and implications

The following transfers and limits are my inferences. Source statements and access details follow.

### What the product algorithm can reuse

The normalized weights here are scalar **observations** with unit observation cost.
For a partition let $E$ be total within-block squared error about arithmetic means.
After merging equal means let $n_j$ be their multiplicities and $D=\prod_j(1+n_j)$.
The budget constrains $E$ exactly, even at equality. The number of classes is free.

1. **Order.** For fixed sizes, ordering the assignments by center can only decrease
   $E$ by the squared-distance exchange argument. Refitting and merging tied centers
   preserves feasibility and can decrease $D$. Thus the product problem admits an
   interval optimum. [1] supplies a last-interval recurrence with size bounds.
   [3] concerns prescribed sizes and optimal assignment at fixed centers.
   Neither step alone selects a size profile under the error budget.
2. **Cost.** Minimizing $\log D$ amounts to summing $g(s)=\log(1+s)$.
   Its increments decrease. At fixed total and class count it favors unequal sizes,
   opposite to the convex balancing costs in [4]. The flow hypothesis there fails.
   Even the word “concave” needs care. In [5] equation (1), putting
   $C(a,b)=g(b-a)$ at endpoints $0,1,2,3$ would require
   $2\log 3\le\log 4+\log 2$, false since $9>8$. That speedup cannot
   be invoked on this cost by scalar concavity alone. [6] concerns a function
   of block sums. With unit entries these are sizes, but the independent error
   constraint depends on which original observations occupy each block.
3. **Approximation.** A multiplicative approximation to $\log D$ alone gives
   $D^{1+\epsilon}$, potentially far too large. The local grid bounds **additive**
   error in the logarithm. More precisely, keep every finite terminal state of
   the prefix DP. For any comparator partition, uncross
   its merged classes and take the resulting interval path. At that path's rounded
   cost the stored solution has no larger $E$ and, after merging, product at most
   $\gamma^n D\le(1+\eta)D$. Thus a single run gives a one-exact approximate
   Pareto set for $(1+E,D)$ in the sense of [2]. The shift handles zero error
   without changing exact comparisons. Scanning it for minimum error among
   products at most $(1+\eta)S$ also implements the dual restricted query for
   product limit $S$ (certify infeasibility at $S$ if the scan is empty).
   The grid and uncrossing supply the needed algorithm. The abstract equivalence
   in [2] alone supplies no runtime for this instance.

### Why width changes the complexity

Write $q$ for the count of balanced occupancy vectors, one count per class.
For $r_H=(D-q)/2$ and $r_T=r_H-1$, uncrossing can change $q$ even with fixed
sizes. The crossing example in the gap note §4 rules out restricting the exact
search to intervals. The product counterexample in the clustering note §4
also rules out fixing this by tie-breaking among product minimizers.

- **Upper bound.** The local uniform estimate $q/D\le(n+1)^{-1/2}$ makes
  the product scheme sufficient at $n+1\ge(8/\epsilon)^2$, including the
  subtraction of one in $r_T$. Below that cutoff enumeration costs
  $2^{O(\epsilon^{-2}\log(2/\epsilon))}$ times polynomial input cost.
  This explains the EPTAS without assuming a polynomial width evaluator.
- **Lower bound.** In [7] the one-type case partitions jobs by load. With
  polynomially bounded integer total load $L>0$, accuracy $1/(2L)$ would
  force an exact makespan by integrality. Combined with the strong hardness
  reported there this explains the familiar EPTAS versus FPTAS distinction.
  In C1453 the small quantity is instead the **threshold** $K_*$, polynomial
  even though the input encodes fine rational distinctions. At $1/(2K_*)$ a
  yes-output must meet threshold for either width. The two forced equal sizes,
  prescribed mean ratio and middle-list extraction make that output checkable.
  This is a selection reduction. Hardness of evaluating $q$ would not suffice.
- **Scope.** [8] approximates how much fits below half the total. Approximate
  mass need not identify an exact target of prescribed cardinality. [9] multiplies
  the given numbers within groups. Here factors arise from **output counts**
  and the correction uses exact arithmetic relations among means. Neither
  analogy transfers strong hardness. The local decision claim is NP-completeness
  with unary threshold, including distinct inputs in any fixed relative
  neighborhood of uniformity. The enumeration bound $D\le4(K+1)$ for
  candidate witnesses explains the unary qualification. Binary thresholds,
  strong hardness and a budget on actual observable error remain outside it.

## Evidence register

Each partial read used the indicated PDF via litcache and local Poppler layout
extraction. Locators specify excerpts only. Preprint links pin versions.
Cache keys and verified SHA-256 values appear below in register order.

1. Nielsen and Nock, [Optimal interval clustering: Application to Bregman clustering and statistical mixture learning](https://arxiv.org/abs/1403.2485v2). **partial**, preprint v2,
   §2.3 opening through the last-cluster bounds on the split index. Lower and
   upper cardinalities restrict the allowed predecessor range.
2. Herzel, Bazgan, Ruzika, Thielen and Vanderpooten, [One-Exact Approximate Pareto Sets](https://arxiv.org/abs/1908.10561v1).
   **partial**, preprint v1, introduction excerpt on positive objectives,
   Definition 7 and Theorem 4 statement and opening proof lines. DualRestrict
   allows slack on the bounded coordinates and preserves the optimum guarantee
   on the first. The theorem relates its solvability to constructing one-exact sets.
3. Malinen and Fränti, [Fixed-sized clusters k-Means](https://arxiv.org/abs/2501.16113v1). **partial**, preprint v1,
   abstract on prescribed sizes and algorithm paragraph on Hungarian matching
   and centroid updates. The pairing minimizes squared cost at the current centers.
4. Lin, He and Xiao, [Balanced Clustering: A Uniform Model and Fast Algorithm](https://doi.org/10.24963/ijcai.2019/414).
   **partial**, IJCAI proceedings PDF, passages around (6), (8), (12) and
   Proposition 1 statement. Squared size and normalized negative entropy are
   balancing examples. Discrete convexity gives a flow formulation of assignment.
5. Stamm and Schaub, [Faster optimal univariate microgaggregation](https://arxiv.org/abs/2401.02381v1).
   **partial**, preprint v1, introduction complexity bullets, quadrangle
   inequality (1), Definition 3.2 and §7.7.3 opening SSE identity.
   Ordered minimizability and the interval inequality are separate properties.
6. Hwang and Rothblum, [Partition-Optimization with Schur Convex Sum Objective Functions](https://doi.org/10.1137/S0895480198347167).
   **partial**, published SIAM PDF, abstract via SIAM web result and
   Theorem 3.2 hypotheses and parts (i)–(ii) via repository PDF.
   A majorizing admissible shape gives consecutive maximizers under the
   stated ordering and sign hypotheses for Schur-convex functions of sums.
7. Jansen and Maack, [An EPTAS for Scheduling on Unrelated Machines of Few Different Types](https://arxiv.org/abs/1701.03263v2).
   **partial**, preprint v2, abstract through the one-type hardness assertion
   and EPTAS description, Theorem 1 statement. The theorem fixes the number
   of machine types. The hardness assertion was read as background in the
   abstract, without tracing its proof.
8. Chen, Lian, Mao and Zhang, [Approximating Partition in Near-Linear Time](https://arxiv.org/abs/2402.11426v2).
   **partial**, preprint v2, introduction definitions of Subset Sum and
   Partition, transition from Theorem 1 and Theorem 2 statement.
   They give a randomized FPTAS for Partition.
9. Ng, Barketau, Cheng and Kovalyov,
   [“Product Partition” and related problems of scheduling and systems reliability: Computational complexity and approximation](https://ideas.repec.org/a/eee/ejores/v207y2010i2p601-604.html).
   **abstract/metadata only**, published article, DOI `10.1016/j.ejor.2010.05.034`.
   IDEAS/RePEc HTML author list and abstract opening via web.run, with
   publisher search snippets. The authors report strong NP-completeness of
   Product Partition. HTML is outside the PDF cache format. No PDF requested.

```text
[1] arXiv:1403.2485 e4b73dec7364911a3ce94986b2a8356ae7fa03b012b1f8670bf24b2446da867d
[2] arXiv:1908.10561 c773ebd50d88b46c15c569321da1cd7b0507c35e6fe3bf6a4602475e9aa1639e
[3] arXiv:2501.16113 bac8da97d002625876cc2dc687fb206c0138fa4d59db654d68200745a96f4252
[4] 10.24963/ijcai.2019/414 82c84c17eccfbf468bc89d5569c29a44bfb7eb5b706440fe1ad9afa4515c9911
[5] arXiv:2401.02381 0849ad63233d33494c0b986039031cc30e6f539f7c4c2877ff5006ee213a150c
[6] 10.1137/S0895480198347167 ed6498ff629d7fd57770cc83fccc33167c63ec1c21f9a7dfc10c33b895655199
[7] arXiv:1701.03263 a822595a20da17323f203e0efe3893d551ea2dfd1d8966906e7f2c8930be7754
[8] arXiv:2402.11426 f1e6fe9bd1c3ed2f9ac5c603e4e6081d18bd36ebab9631e65b7e696544c8fdf8
```

## Search record and coverage

12 December 2026. web.run search_query, short responses. For each query
I screened the first four title/URL lines (first four lines containing
`(http`, first 135 characters each), 92 occurrences including duplicates.
I inspected selected snippets for relevance and identifiers. I retained
direct comparisons on scalar order, size costs, exact versus relaxed budgets,
or weighted partition approximation and a product terminology check.
I stopped at nine works. Search strings in order follow.

```text
one dimensional clustering size constraints interval clustering k means Nielsen Nock
"product of cluster sizes" clustering optimization size penalty logarithm
one dimensional clustering concave convex partition costs ordered optimal partition Hwang
cardinality constrained k-means one dimensional prescribed cluster sizes NP hard
EPTAS scheduling identical machines convex load balancing no FPTAS partition
partition subset sum FPTAS equal cardinality weighted partition approximation
entropy constrained scalar quantization optimal contiguous cells squared error
arxiv EPTAS scheduling identical machines Lp norms Jansen load balancing
arxiv multiplicative shortest path restricted shortest path FPTAS resource constrained DAG
arxiv "cluster sizes" "logarithm" clustering concave penalty unbalanced clustering
arxiv partition FPTAS partition problem Bringmann
"one-dimensional" "size" k means prescribed sizes clustering complexity Pyatkin
"multiplicative" "FPTAS" shortest path product reliability constrained most reliable path
"EPTAS" "strongly NP-hard" makespan identical machines arxiv efficient polynomial time approximation scheme
"concave" "cluster size" penalty clustering cardinality regularization concave function
"partition" "convex" "consecutive" optimal partitioning sum Hwang Schur convex
site:arxiv.org one exact approximate pareto sets shortest path
site:arxiv.org univariate microaggregation optimal squared error size constraints
site:arxiv.org EPTAS Nash social welfare identical valuations product partition
"product partition" related problems scheduling reliability DOI FPTAS
"cluster sizes" "concave" clustering unbalanced size penalty sum of squares balanced k-means arxiv regularized
"product of the sizes" clusters clustering partition optimization one dimensional k-means
regularized k means balanced "cluster sizes" sum squared sizes arxiv exclusive lasso clustering
```

All nine intended records were accessible at the indicated depths. Cache
lookups preceded PDF retrieval. All eight PDFs were added and individually
rehashed against the manifest. No failed access was treated as a negative.
MathSciNet, zbMATH Open, Google Scholar and citation graphs **NOT COVERED**.
No forward enumeration, exhaustive absence claim or change to a novelty
verdict or its downstream surfaces.

## Mystery ledger · ej + tt

The one-exact formulation settles whether changing the distortion budget
requires a new grid run. It does not. The four-endpoint test settles the
apparent concavity shortcut. A faster DP would need a property of the
combined states beyond that test. The comparison leaves the gap note's
binary-threshold membership question open. It would require a succinct
verification argument beyond enumeration up to the numerical threshold.
