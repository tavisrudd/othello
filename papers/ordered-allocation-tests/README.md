# How Many Lists Identify a Two-Resource Allocation Table?

Tavis Rudd · December 2026

[Manuscript (PDF) ↗](https://tavisrudd.github.io/ordered-allocation-tests/main.pdf) · [TeX source](main.tex)

An unknown nondecreasing binary table, zero at the origin, gives the value of the resources left after selecting jobs. We append jobs to lists and observe the exact optimal total after each append. For two resources with smaller capacity *s* and positive integer rewards, we prove that the minimum is *s* + 1 lists when all jobs have one option and must fit together. Allowing displacement gives a minimum of ⌈*s*/2⌉ + 1, even with menus of alternatives. With freely chosen rational rewards at least one, single options retain this minimum while menus need exactly two lists. For any fixed positive reward floor below one, a menu can reveal an entire row in one reading and one list suffices. Choosing each append adaptively leaves all five minima unchanged.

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
