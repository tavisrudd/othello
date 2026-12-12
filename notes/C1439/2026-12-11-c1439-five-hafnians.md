# C1439 · What the pentagon gauge sees at five elliptic factors

11 December 2026 · Response to Neon's proposed five-cusp step. Direct proof over $\mathbf C$, with no reliance on a Gröbner run. The input is a marked product of five smooth elliptic curves. We consider only the odd characteristic odd on **each** factor. The displayed cone is in the ten off-diagonal directions.

**Result.** The five principal four-Hafnians cut out a reduced complete intersection with seven irreducible components. Five are split quadrics of degree two. The other two are diagonal translates of the degree-eleven toric cone of the second hypersimplex of size five. Each of the latter is singular at the vertex. For this characteristic the nonsplit part of the gradient germ has multiplicity 22. Its tangent cycle consists of the two toric components, each once, times the five smooth diagonal directions. It cannot be two smooth embedded branches. The number of irreducible analytic nonsplit branches is at most two. The tangent calculation alone does not distinguish one from two and does not identify the normalization.

## Exact elimination

Write $x_{ij}=x_{ji}$ for the edge coordinates. The equation for any four vertices is the sum of the three products on opposite edges. Work on $h=x_{12}\ne0$ and put $a_i=x_{1i}, b_i=x_{2i}$ for $i=3,4,5$. Eliminate
\[
 x_{ij}=-(a_i b_j+a_j b_i)/h,\qquad 3\le i<j\le5.
\]
The other two equations become
\[
 \sum_i b_i a_j a_k=\sum_i a_i b_j b_k=0,\qquad \{i,j,k\}=\{3,4,5\}.
\]
If a column $(a_i,b_i)$ is zero, vertex $i$ is isolated. If $a_i=0$ but $b_i\ne0$, the first equation forces another $a_j=0$. Unless a column is zero the second then forces the third $a_k=0$. Thus the four vertices other than vertex 2 are independent and the support is contained in a star. The symmetric case is identical.

When all six entries are nonzero, $a_i/b_i$ have vanishing first and second elementary functions. They are a common scalar times $1,\zeta,\zeta^2$ in some order, $\zeta$ a primitive cube root. All other entries are nonzero. Modulo scaling $x_{ij}\mapsto d_i d_j x_{ij}$, there are two possibilities, since cyclic rotation of the three ratios is absorbed by a common scalar. Indeed the scalings match the ratios and $h$ first, then all $b_i$, and elimination fixes everything else. Representatives are $1$ on a marked pentagon and $\zeta$ or $\zeta^2$ on its diagonals. Substitution gives $1+\zeta+\zeta^2=0$ in each equation. They are inequivalent since the edge scalings fixing the pentagon have all $d_i$ equal to the same sign. A permutation can swap the two orbits, for example the permutation on the cyclic labels given by multiplication by two exchanges pentagon and diagonals. A star lies in both orbit closures by taking one vertex factor proportional to $t^{-1}$ and all others proportional to $t$, then taking limits for any zero edges. These arguments cover every nonzero edge chart.

Each isolated-vertex locus is the irreducible quadric for the four remaining vertices in its six edge coordinates. The two other cones are the closures of the images $(d_i)\mapsto (c_{ij}d_i d_j)$ with the two constant patterns $c$ above. They have dimension five and full linear span in ten dimensions. Thus the ideal has height five and is a complete intersection. It is generically reduced on the two tori by the two independent elementary-function differentials at distinct ratios. At an isolated vertex, say column 5 zero, the remaining two equations are linear in $a_5,b_5$ with coefficient rows
\[
 (b_3a_4+b_4a_3,a_3a_4),\qquad (b_3b_4,a_3b_4+a_4b_3).
\]
Their determinant is generically nonzero. This proves reducedness by unmixedness. Bézout gives total degree $2^5=32$. The two orbit closures have the same degree by diagonal rescaling, hence each has degree $(32-5\cdot2)/2=11$. Their full linear span shows singularity at the vertex.

## Passage to the analytic gradient equations

In the heat expansion about a diagonal period, a nonzero first theta derivative requires odd differentiation on every elliptic factor. For the derivative in direction $i$ the lowest terms pair the other four indices, giving the four-Hafnian up to a common nonzero scalar. Diagonal changes contribute only in higher degree. These five initial forms are a regular sequence by the calculation above. Thus the associated graded ring for the maximal ideal is exactly the quotient by them with five free diagonal variables. This is the regular-sequence initial-form criterion, obtained successively by using that multiplication by the next initial form is injective. In particular the analytic germ is reduced and pure of dimension ten.

Splitting off elliptic factor $i$ and imposing the remaining even theta constant gives one ten-dimensional component with initial quadric the corresponding isolated-vertex component, by the same heat expansion. Its tangent cone is irreducible and reduced. These account for the five split components. Indeed locally a polarized decomposition occurs in one of finitely many block charts through the center by uniqueness of polarized factors and local finiteness. A $2+3$ splitting has dimension nine. In the other cases a split elliptic with the all-odd label forces the indicated even theta constant. The remaining components are generically indecomposable, hence in the intermediate-Jacobian closure by the genus-five gradient classification in `2026-12-11-c1439-double-cusp.md`. Additivity of tangent cycles (or specialization of the component cycles under dilation) removes the five quadrics with multiplicity one. Every remaining tenfold branch must contribute at least one of the two degree-eleven cones. A smooth branch would have a degree-one tangent plane, impossible. This says nothing about branches from the other characteristics with three odd factors.

## Mystery ledger

The ej + tt check was to remove the nonzero-edge assumption and test the proposed smoothness conclusion. It gives the seven components and multiplicity above. The open questions are whether the two degree-eleven tangent components separate analytically, what the normalization does at their common star directions, and how the three-odd labels meet this locus. For a future five-cusp construction the monomial map also contracts entire coordinate axes, so it is not itself a finite normalization map.

Source boundary is partial, no full-text read for this argument. See the genus-five table of [Grushevsky–Salvati Manni](https://arxiv.org/pdf/2307.05238v2), cache `arXiv:2307.05238` SHA-256 `07c4aa2ae8865a8468629444ec8f7539fb1f46cb1bd53a44809c69aa1c17dad6`, and [Cheltsov–Marquand–Tschinkel–Zhang II](https://arxiv.org/pdf/2405.02744v2), Lemma 8.3, cache `arXiv:2405.02744` SHA-256 `30b5afc9fc5e04ca2c73fe36adb0b466261c639fc72484c3350878a23d9af493`, for the two cube-root coefficients and alternating-group action under their hypothesis. This proof makes no assertion of priority.
