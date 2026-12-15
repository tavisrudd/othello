# Sharp Traversal Bounds for Local Quantum Circuits

Tavis Rudd · December 2026

[Preprint (PDF)](main.pdf) · [TeX source](main.tex)

How little probability can a local circuit leave outside two orthogonal subspaces while transferring a state between them? When each gate has zero matrix elements from source to target, we prove that the sum of the intermediate outside probabilities is at least the final target probability. Two-qubit gates on three qubits attain the optimal peak $1/(m-1)$ for exact transfer in every length $m\ge2$. We also determine the sharp order of the peak energy guaranteed by the commuting Hamiltonian construction of Gosset, Mehta and Vidick. For a fixed lower bound on the sum of the two input layers, the order changes from $m^{-2}$ below one to $m^{-3/2}$ at one and $m^{-1}$ above one. The inverse-square regime requires input layers that do not commute. A signed probability tracks the transfer even when the two layers interfere.

## Reading the proof

- [The one-step bound](main.tex) bounds the net increase in target probability at each gate. Adding these gains gives the traversal bound.
- [Matching circuits](circuits.tex) attain the bound for two-qubit gates on three qubits. Prescribing a final superposition can instead force a strict gap.
- [Imperfect separation](defects.tex) gives the exact peak recursion and cumulative cost when small direct transitions are allowed.
- [The commuting Hamiltonian](commuting.tex) uses the same estimate on two registers to control interference in a ground state connectivity problem.
- [The sharp energy scales](transition.tex) follow from a signed probability and an eight-qubit circuit attaining the bounds up to absolute factors.

## Why commutation matters

Two input layers can fail to commute even when adding two registers makes all the Hamiltonian terms commute. Below the threshold one, that freedom lets the circuit move probability by alternating two transfers with unequal weights. If the original layers commute as well, the sharp order for each fixed positive threshold below one is $m^{-3/2}$. These are energy bounds for the same construction, with no change to the complexity reduction.

## Related work

[Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes](https://github.com/tavisrudd/transversal-survival) studies continuous products of gates on a fixed partition of a stabilizer code. Here successive gates may overlap. The cost is the probability outside two chosen subspaces at gate boundaries, with no measurement during the circuit.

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

Tavis Rudd, *Sharp Traversal Bounds for Local Quantum Circuits*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
