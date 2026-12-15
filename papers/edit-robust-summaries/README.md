# Counting Grid Sets with Few Predecessors

Tavis Rudd · December 2026

[Manuscript (PDF)](main.pdf) · [TeX source](main.tex) · [Build and verification](#build-and-verification)

Call a subset of a grid *k*-thin if each member lies above at most *k* others in the componentwise order. We prove that the number of *k*-thin subsets of an R × R grid is exp((1 + o(1)) πR√(k/3)) as k → ∞ with k = o(R²), and give an explicit formula for k = 1. The constant comes from a weighting of the vertices on the boundary path of the set, matched by a random band whose density decays with depth. The *k*-thin sets are the states that a summary of the grid must distinguish if it is to answer every dominance query after *k* changes to the data. For scores 0, …, S on a grid of side *n* in fixed dimension d ≥ 2, such a summary needs Θ(nᵈ log(1 + S(k+1)^(1/d)/n)) bits, uniformly in *n*, *S* and k < nᵈ. In the plane the space is asymptotic to (π/(√3 ln 2)) SR√k bits when k → ∞ and S√k/R → 0.

## Build and verification

`make update` builds the PDF. `make check` rebuilds it and compares the bytes.

Only the table of growth constants depends on computation. `verification/transfer.py 3` solves the transfer system of the rationality theorem exactly for k = 0, 1, 2, 3 and compares the series with exhaustive counts on small grids. It needs Python 3 and SymPy. `verification/check_enumeration.py` needs only Python 3. It counts *k*-thin sets by a row recursion and compares the counts for k = 1 with the explicit formula. It also fits the denominators of the generating functions to the counts, as a second route to the table.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## License

See [LICENSE](LICENSE).
