# How Many Lists Identify a Two-Resource Allocation Table?

Tavis Rudd · December 2026

[Manuscript (PDF) ↗](https://tavisrudd.github.io/ordered-allocation-tests/main.pdf) · [TeX source](main.tex)

An unknown binary table gives the value of the resources left after selecting jobs. We append jobs to lists and observe the optimal total value after each append. For two resources with smaller capacity *s*, we prove that the minimum number of lists is *s* + 1 if all jobs in each list must fit together and ⌈*s*/2⌉ + 1 if jobs may displace one another, with positive integer rewards. The latter count allows each job to offer a menu of alternatives. With exact rational rewards at least one, menus reduce the minimum to two. A single list suffices if the reward floor is any fixed positive number below one. Fractional rewards can encode a whole row in one observation. All minima hold even when earlier answers guide every append.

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
