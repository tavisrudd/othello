# C1447 · What pair and triple refinement can see

**Lane**: `gem-mining` · 12 December 2026 · Private corollary for checking, outside the refereed graph note

This calculation concerns **every** gluing of §1 of `2026-12-12-graph-gluing.md`, including arbitrary permutations, for fixed $d=2n\ge4$ and $q$. No literature verdict. The point is to explain why the double perpendiculars find information that pair counts miss.

## Six relations

Use $s=q^{d-1}$, $u=q^{d-2}$, $w=q^{d-3}$, $N_i=(q^i-1)/(q-1)$, $v=s N_d$. On the vertex set let $I,J$ denote identity and all ones. Use $E$ for the equivalence relation of the fibres, $R$ for orthogonality of their residues (the entire blocks), $D$ for the matched relation and $F=E\circ D$ for their entrywise intersection. In this note $R$ is a matrix, not the exceptional function. The six disjoint nonempty relations are
\[
 I,\quad F-I,\quad E-F,\quad D-F,\quad R-E-D+F,\quad J-R .
\]
They sum to $J$ and have symmetric matrices. Their span is closed under entrywise multiplication. For ordinary multiplication, let $H=u E+N_{d-2}J$. Then
\[
\begin{array}{lll}
 E^2=sE,& EF=uE,&
 F^2=uF .
\end{array}
\]

The other products are
\[
\begin{aligned}
 ER&=sR,& FR&=uR,& ED&=uR,\\
 R^2&=sH,& RD&=uH,& FD&=uF+w(R-E),\\
 D^2&=u^2 I+(u-w)N_{d-2}E+wN_{d-2}J .
\end{aligned}
\]
Products with $J$ are given by row sums $1,v,s,sN_{d-1},uN_{d-1},u$ for $I,J,E,R,D,F$ respectively. Products in reverse order agree by transposition.

Indeed $F$ is the equivalence relation inside each fibre given by its diagonal direction. For $FD$ the test inside the starting fibre uses that same direction on the diagonal, and two independent directions in each supported off-diagonal block. For $R^2,RD$ the number of common residue tests is $N_{d-1}$ on the same fibre and $N_{d-2}$ otherwise. The formula for $D^2$ is the common-test count in the gluing proof, with diagonal $uN_{d-1}$. The remaining identities follow by block sums.

This is a symmetric association scheme of rank six. It is the smallest coherent algebra of either graph. Starting with adjacency, $I,J$, common-neighbour counts recover $E$ by entrywise interpolation on distinct pairs. For $X$, $D=J-X$ and $R=ED/u$. For $Y$, $R=EY/(s-u)$ and $D=R-Y$. In both cases $F=E\circ D$ finishes the recovery. Thus the six relations are really forced, even when $q=2$.

## A strict gap between pairs and triples

Use joint refinement, starting tuples with equality and adjacency of their entries. For each tuple record its old colour and the multiset, as a single vertex varies, of the vector of colours obtained by replacing each coordinate in turn by that same vertex.

For ordered pairs this refinement gives exactly the six relations. It cannot split a relation because each multiset is determined by the multiplication table. Conversely, at stability the colour span is closed under multiplication, entrywise multiplication and transposition and contains the adjacency, $I,J$. The preceding recovery applies. Since the initial unions, intersection numbers and valencies coincide across all gluings of the same parameters in a fixed graph family, even the colour histograms cannot distinguish them. The same table gives identical traces of every power of adjacency, hence identical spectra.

For ordered triples the stable colour determines the stable pair colours of all subpairs. Induct on refinement rounds by projecting the joint multiset to the two replacements in those positions. The triple $(P,Q,S)$ then records whether there is a vertex $T$ with $P\,D\,T$, $Q\,D\,T$, $S\not D T$, by looking at the three replacements. Consequently the colour of $(P,Q,Q)$ after another round gives $|\{P,Q\}^{DD}|$. It also knows whether $P,Q$ have distinct residues, whether their residues are orthogonal, and whether the endpoints are matched.

For even $q$, the pure exceptional graph and either ring graph thus agree under pair refinement and separate under triple refinement. On nonorthogonal residues the counts are $2q$ and $q(q+1)$ respectively, by §3 of the reconstruction note. In the binary example of the gluing note the same comparison on unmatched pairs over distinct orthogonal residues gives four rather than six. This proves a separation for specific comparisons. It does not establish that triple refinement distinguishes every pair of slopes or identifies any graph against all other graphs.

## Mystery ledger · ej + tt

The common design parameters understate the coincidence. Even the entire pair multiplication table is fixed by the affine fibres and residue design. The first distinguishing counts above come from triple refinement. The separation of two nonzero exceptional slopes, and of the two ring types by bounded refinement dimension, remain open in this calculation.
