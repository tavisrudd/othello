# When Adaptation Saves Lists in Two-Resource Allocation

Tavis Rudd · December 2026

[Manuscript (PDF) ↗](https://tavisrudd.github.io/ordered-allocation-tests/main.pdf) · [TeX source](main.tex)

An unknown monotone binary table tells whether the resources left after selecting jobs suffice to finish a task. We append immutable menus to lists and observe only the optimal total reward after each append, including one unit for finishing. How many fresh lists are needed to identify the table? For two resources with smaller capacity $s$ and rewards $1+j/q$ for nonnegative integers $j$, we prove that adaptive strategies need $s/(q(q+1))+O(1)$ lists in the worst case. Fixed designs need $\Theta(1+s/q)$ lists. On a square of capacity $n^2$ per resource with $q=n$, four adaptive lists suffice while every fixed design needs at least $n/4$. A staircase search works despite the accumulation of old offers because each earlier failure limits what those offers can earn together.

## Build

Run `make update` to build the PDF with Nix. Run `make check` to rebuild it and compare the bytes.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## License

See [LICENSE](LICENSE).
