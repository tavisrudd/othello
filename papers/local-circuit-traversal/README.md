# Sharp Traversal Bounds for Local Quantum Circuits

Tavis Rudd · December 2026

[Preprint (PDF)](main.pdf) · [TeX source](main.tex)

How little probability can a local circuit leave outside two subspaces while transferring a state from one to the other? Suppose the subspaces are orthogonal and each gate has zero matrix elements from the source to the target. We prove that the sum of the intermediate outside probabilities is at least the final probability in the target. For exact transfer in $m$ gates the peak is therefore at least $1/(m-1)$. Three-qubit gates attain this bound on four qubits for every $m\ge2$. Two-qubit gates attain the same order on the three-qubit example of Gharibian and Sikora. The proof bounds the increase in target probability at each gate by the outside probability immediately before it. Applied to the commuting Hamiltonian of Gosset, Mehta and Vidick, it improves the soundness bound from order $\beta^2/m^6$ to order $\beta/m^2$, where $\beta$ is the lower bound on the input energy.

## Reading the proof

- [The one-step bound](main.tex) bounds the net increase in target probability at each gate. Adding these gains gives the traversal bound.
- [Matching circuits](main.tex) show how to keep the outside probability constant during a transfer on four qubits and how to transfer between two three-bit strings with two-qubit gates.
- [The commuting Hamiltonian](commuting.tex) uses the same estimate on two registers to control interference in a ground state connectivity problem.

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
