# The three height contributions at 11

**Exact, computer-assisted, 4 December 2026.** For the classes $A,B$ on the symmetric fifth of 176c2, the finite contribution to the height matrix in the approved rational normalization is
$$
  \log 11\,\begin{pmatrix}0&0\\0&496/45\end{pmatrix}.
$$
All finite places away from 11 contribute zero. Before multiplying by the height factor $-1/7680$, the coefficients of $\log 11$ in the three local means of the rational functions are $0,0,-253952/3$. These values use the [specified positive sign and global scalar](../stage4-normalization/README.md).

For each $ij=zz,zw,ww$, one archimedean scalar remains,
$$
 I_{ij}=\int_{E(\mathbb C)^5}\log|f_{ij}|\,d\mu_{\rm Haar},
 \qquad \mu_{\rm Haar}(E(\mathbb C)^5)=1 .
$$
Here $f_{ij}$ is the rational function of the original trace surfaces in the same normalization. The three global heights are $-I_{zz}/7680$, $-I_{zw}/7680$, and $-I_{ww}/7680+(496/45)\log 11$. The finite coefficients depend on the scalar convention. The three real means and the regulator remain unevaluated.

## From the marked squares to the signed means

Use $v_s(s)=1$, $s^2=-11$, with target period six. For one marking pair and signed permutation $g$, let $F_g$ be the projected effective cycle's valuation relative to the zero vertex. Its abscissa polynomial retains the pushforward multiplicity. For each nonempty support $S$, write $h_{g,S}=2F_g(2\mathbf1_S)$. There are 3,840 group elements, with character $\chi(g)$ the product of the five coordinate signs and the permutation sign. Each abscissa pullback has a separate set of 32 sheets.

The first surface has 15 squares of side slope six through zero. The reciprocal surface has 45 squares of side slope two. Their actual vertices come from the witnessed component incidences. Every vertex coordinate is even modulo six. After addition the source box has four columns, two from each square. Lower-dimensional cells and rank-deficient boxes have image dimension at most three. On each full-rank cell the initial map has lattice index equal to the gcd of the maximal minors, by the fixed-radius monomial degree argument applied to the four independent parameters of the product. This gives the proper-image multiplicities also when the two input surfaces coincide. [Geometry](fano-squares.md) · [Marked vertices and offsets](pilot.md) · [Three-division formula](three-division.md)

For a source box with columns $D$, origin $b$, and signed support direction $v$, solve
$$
   b+Dy=6k+tv+\epsilon h,\qquad y\in[0,1]^4,\quad |t|\le 2.
$$
A transverse crossing contributes $|\det[D,-v]|(2-|t|)$ to the zero sum. At a face the sign of the first-order parameter derivative resolves incidence. The pole walls supply $4\sum_{j\in S}d_{g,j}$. The pole sum minus the zero sum gives $h_{g,S}$, including when the limiting segment lies in a wall. This follows from the symmetric second difference of the continuous valuation. Reversing or interchanging square parameters and translating the origin by a period preserve every weight. The native driver uses these identities to share transformed right squares and enumerates every labelled group element and support. [Segment and boundary convention](cost.md)

Write $U_k=\sum_{g,\,|S|=k}\chi(g)h_{g,S}$. The signed multidegrees and signed sum of squared indices vanish for each entry. Each surface contains every pair of its slope lines once. Permuting the input coordinates of the second surface preserves this collection whatever the vertex offsets. At fixed sign mask the sums of squared minors and squared indices are therefore independent of the permutation. The permutation signs cancel. Only the anchor part of the three-division formula survives.

| Pair | $U_1$ | $U_2$ | $U_3$ | $U_4$ | $U_5$ | $\sum 2^k U_k$ |
|---|---:|---:|---:|---:|---:|---:|
| $zz$ | 0 | 0 | 0 | 0 | 0 | 0 |
| $zw$ | 0 | 0 | 0 | 0 | 0 | 0 |
| $ww$ | 6,356,992 | 14,319,616 | 13,910,016 | 6,455,296 | 1,392,640 | 329,121,792 |

Division by $2\cdot243$ gives the signed mean in $v_s$ units. A further division by two converts to $v_{11}$. The three signed projected means for one marking pair are $0,0,1015808/3$. At 11 inertia swaps the markings and fixes the elliptic target skeleton pointwise. It preserves the multiplicities of each transported surface, so each of the four marking pairs in the rational trace gives the same tropical input. Norming the rational function along the 32 abscissa sheets doubles the signed projected divisor. Its zero-vertex value fixes the additive constant. These facts give the factor $-4(2/32)=-1/4$ from the one-pair projected valuation mean to the rational log-mean coefficient. The comparison of the two representatives applies at 11. [Normalization and inertia proof](full-normalization.md)

## Independent checks and replay

The native generator covers 11,520 rows and 357,120 nonzero-support anchors. Each row of the compressed certificate gives the input pair, permutation, sign mask, character, five multidegrees, sum of squared source indices before the 32 sheets, and 31 doubled valuation differences. Output coordinate $j$ uses input coordinate $p[j]$ and mask bit $j$, starting at zero. Anchor columns use increasing nonzero binary support masks. [Table](full-anchors.txt.xz) · [Signed sums](full-results.txt) · [Hashes](full.sha256)

- The checker verifies all 57,600 multidegrees against the algebraic four-coordinate mixed intersection formula and independently computes the unsigned index sums from integer minors. It checks the anchor permutations under source symmetries and source exchange on every applicable row. Six anchors also use a separate determinant evaluator with a different infinitesimal displacement. Python supplies independent checking and rational arithmetic. The production generator uses native Rust linked to Ergodis.
- For $zz$ and $zw$, the first surface is inversion invariant as a weighted tropical cycle. Total inversion acts trivially after folding and changes $\chi$ to its negative, pairing $g$ with $-g$ at each anchor. The certificate checks every such pair.
- For $ww$, eight signed permutations stabilize the multiset of reciprocal squares. Their left and right actions together with source exchange give 62 orbits. A second native calculation starts from the original square orientations and recomputes all 31 anchors of every representative using the pilot's scalar Bareiss determinants, all 32 individual sheets and the reversed displacement-coordinate order. The orbit identities checked on the full table extend these 1,922 checks to every reciprocal anchor.
- The box regression compares 4,650 weights against the scalar counter, verifies minors and indices, and checks allocations and the inner scan's disassembly. Both complete algorithms use the same geometric description of the source. Its marked lines, component incidences and intersection controls have their own replay. [Pilot geometry](README.md)

From Othello, in the pinned native shell:

```sh
nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-weights/full-replay.sh --check
nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-weights/full-control.sh
nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-weights/full-box-test.sh
```

The first command regenerates the complete table and compares bytes. The second independently checks the only nonzero entry. To regenerate the geometry from the marked lines, run `nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-weights/replay.sh --check`. Each full weight run waits for a clear Lean build probe and runs under `choom -n 1000` with at most 12 workers.

## Mystery ledger

| Question | Outcome |
|---|---|
| Why do both entries involving $A$ vanish at every anchor? | The origin-based $z$ squares fill inversion-invariant subtori. Opposite signed group elements cancel before integration. |
| Could multidegree or absolute wall index alone explain the $BB$ term? | Both corrections have signed sum zero. The positions of the reciprocal squares enter the surviving anchor sum. |
| Does the finite contribution determine the regulator? | The normalized finite matrix has rank one. The real means in all three global entries remain open. |
