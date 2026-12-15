# Sharp Mean Leakage Costs for Transversal Logical Gates

Tavis Rudd · December 2026

[Preprint (PDF)](main.pdf) · [TeX source](main.tex)

A sum of fixed one-site Hamiltonians implements a logical Pauli $Z$ in unit time. How little probability can leave the code on average during the gate? We minimize the worst fixed-input mean over all encodings of distance at least $d$ and generators of half spectral width at most $L$. The minimum is $(\pi+o(1))d/L$ as both $d$ and $L/d$ tend to infinity. At fixed distance the leading constant is the minimum norm of polynomial derivative evaluation on an interval, after rescaling. We realize every compatible pair of even and odd energy distributions by a qubit code and reduce the leakage to a collision probability. A weighted polynomial estimate gives the sharp constant even when the spectral budget grows more slowly than the square of the distance.

## Why the mean matters

A gate can act exactly on the code at the end while leaving the code almost entirely halfway through. If a test time is chosen uniformly and the input is fixed in advance, the mean is the chance that the test fails. We optimize that chance over the code design too. The result gives a limit on what any design with the same distance and generator budget can achieve.

## Reading the proof

- [The spectral reduction](laws.tex) turns the two logical signs into even and odd charges. Encoded labels let a physical code realize both distributions even when their largest atoms occupy adjacent charges.
- [The sharp cost](cost.tex) comes from balancing those two atoms with small tails. A polynomial separates the atoms. A linear program shows how cheaply the tails can compensate.
- At the minimum feasible budget, the distributions are forced by finite differences. At large budgets, near-optimal distributions concentrate at neighbouring charges near the middle of the spectrum.

## Related work

[Sharp Product Bounds under Limited Independence and a Distance-Five Threshold for Quantum Codes](https://github.com/tavisrudd/limited-independence-leakage) develops the encoded labels used here for pure codes. [Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes](https://github.com/tavisrudd/transversal-survival) asks what happens at the worst instant on a fixed code. Here the generator stays constant in time, and the code can vary with the budget.

## Build

With Nix flakes enabled, run `make check` to rebuild and compare the PDF byte for byte.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Sharp Mean Leakage Costs for Transversal Logical Gates*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
