# C1459 · What the five-edge group remembers

12 December 2026. Private, cubic-threefolds. No release, claim of priority or public alias. The proof treats homogeneous compact periods. The morning release of `skewness-distribution` is separate.

## Main result

For odd $n=2r+1\ge3$ and positive masses with distinct subset sums, the one-parameter group on free middle homology is determined by its simultaneous congruence images. In Part I §1 the formula gives a discrete membership test with the inclusion of the translate lattice as an input. Above $r+1$ the local groups are full. At the remaining odd primes the criterion uses the discriminant action. At two the exact formula is a finite test in the binary cube with antipodal edges. For $n\ge5$, $2^{r+1}\operatorname{lcm}(1,\ldots,r+1)^2$ is a sufficient ambient level. The theorem supplies no fast complexity bound.

At three edges the group is conjugate to $\Gamma_0(2)$, of index three and least level two. At five edges the least level is **48**. The discrete group index in the rank-twelve unimodular symplectic group is
\[
                   (3^{12}-1)2^{56}|\operatorname{Sp}_{12}(\mathbb F_2)|.
\]
The number 192 instead measures the translate lattice. Neither of these five-edge results is about the rank-four equal-mass pencil.

## Read and replay

1. `sunset/sunset-congruence.pdf` at 2ff716078, fourteen pages, has the full group proof assuming the geometric results of `notes/C1458/sunset/sunset-monodromy.pdf` and its C1455 companion. The sources for its three parts are `2026-12-12-congruence.md`, `2026-12-12-five-edges.md` and `2026-12-12-winding.md`. The title and orientation are in `sunset/sunset-congruence.tex`. The supplied Makefile typesets the Markdown directly through Pandoc.
2. `sunset/level-guide.pdf` at e9e9da26b, cover plus seven plates, gives the visual proof of the five-edge result. Start at the $16\times16$ pairing chart, then follow the successive layers $30,67,78$. Plate 1 distinguishes the lattice index, the group index and the congruence level. There is no public repository to link. The plots are deterministic vector constructions from the stated formulas.
3. Rebuild in this checkout with `make -C notes/C1459/sunset -B check` with Pandoc 3.7.0.2, GNU Make, ripgrep, Poppler and the same pdfLaTeX environment as `papers/skewness-distribution`. This session used the TeX and Poppler store binaries of that development environment with Pandoc on PATH. The checks test page count and running labels of the plates, text of all three parts, and LaTeX warnings and box diagnostics. Both forced builds agreed byte for byte. The three source links were checked in the PDF annotation list. Individual page inspections covered layout, exact figure labels and grayscale.

| File | SHA-256 |
|---|---|
| `sunset-congruence.pdf` | `ce278d99a8da1f0fc2b74d875d6042335515ad382fa8d162947b7ab189bc6d55` |
| `level-guide.pdf` | `43819a33c0c7a12ec3c885512acc25b3784d74b80fb9ac0af5cfc75f3d154f4a` |

No generated calculation is a mathematical input. The proof is by hand, including the dimension, rank, index and minimal-level calculations. The chart encodes Hamming distances, with the formulas proved in the text.

## Evidence gates

- One independent journal-style check of the general result at 392fa846a, followed by revisions through 6f9d2ba9c, verified the geometric interface, the singular odd primes including three, the finite characteristic-two reduction and prime independence. The revisions state the role of the marking and the rank restriction on the congruence subgroup theorem.
- Two separate fresh readings of the five-edge calculation verified the signs and layers, the discriminant action and the marking-independent obstruction at eight. Revisions through ce0d5c349 distinguish integral lifts in the divided sums, the actual twice-incidence matrix and the forced dimension contradiction. A further combined read including the elementary three-edge argument led to 9504636a6. The independent winding read led to the explicit finite quotient argument in c2b46a0be.
- A separate cold visual reading prompted the parity table, explicit trace of the extra winding direction in layer one, the integral pairing labels, and the degree-four divisibility check. The revised pages were rendered, reviewed and rebuilt.
- The source register `2026-12-12-comparison.md` includes the direct five-parameter comparison and the two external theorem checks. These are selected primary passages, not a priority audit to completion. The existing rank-twelve monodromy matrices should be credited. Our finite-index input is C1458 for the fixed-mass pencil.

## Mystery ledger · ej + tt

1. Settled. The full parameter complement has independent coordinate turns, whereas a momentum loop has equal winding in every coordinate. Goto's generator theorem gives the upper inclusion. The moving-puncture argument of C1458 gives the lower inclusion. The second difference and a pairing of absolute value two reduce the infinite list to the binary directions.
2. Settled. Reduction on a singular alternating space loses central parameters. Keeping the maps from the dual lattice to the translate lattice recovers them. At two the free-module calculation uses a triangular chart with no division by two. A shortest-path commutator supplies each permitted leading direction.
3. Settled. The universal level bound 288 is not sharp for five edges. The six-neighbour relation supplies the final mixed direction at two. The first two deficits give exponent 59 and the diagonal winding accounts for exactly three powers of two. The obstruction at eight works for every possible ambient marking. At three the criterion fixes a vector and hence is twice as restrictive as the line criterion.
4. Extra consequence. Part III proves that the full discriminant action has exact order $\operatorname{lcm}(1,\ldots,r+1)$, using the symmetric middle-degree witness for a prime power. The sphere-transvection subgroup is itself arithmetic. At five edges the winding quotient has order 24 while the discriminant sees only six, so its kernel has order four.
5. Open. For odd $n\ge7$ the finite formula still leaves the least ambient level and index in closed form unresolved. A uniform proof would have to control the relations after projection from the free binary cube, and which directions survive for the actual overlattice. The marked comparison with the existing five-parameter matrices is useful independently. Even edge count, additional mass equalities and arbitrary threshold collisions need their own arguments. No thinness assertion follows.

All of this addresses the planned congruence calculation. No incidental lead required a separate discovery entry.
