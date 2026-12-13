# Two-Batch Recovery of Projective Line Records at the Unique Decoding Radius

Tavis Rudd · December 2026

[Manuscript (PDF)](main.pdf) · [TeX source](main.tex) · [Build](#building-the-paper)

We study the number of records needed to recover a whole message
from a corrupted array indexed by the lines of a finite projective
space. Each record measures how the lifted points on one line depart
from linearity. For a fixed field and $U$ points, we prove that two
batches of randomized reads suffice with $O(U)$ probes at the full
unique decoding radius. Both fixed randomized lists and deterministic
adaptive strategies require $\Omega(U^2)$ probes for the same success
probability of two thirds. With probability at least two thirds, the first inconclusive local vote, if any,
identifies enough lines to cover every later request for data.
The bounds hold at every finite precision when a probe returns the
complete record. Deciding whether the input meets the fault promise
requires order $U^2$ probes even with randomized adaptation.

## Access model

Each probe returns one complete line record or an erasure. The
received array is fixed before the reader draws its private coins.
With $e$ replacements, $s$ erasures and $J$ lines through each
point, the promise is $2e+s<J-1$. A second batch can change which
addresses are read after seeing the first replies. The cost counts
distinct addresses even on failed trials. Digit computations can
still be sequential.

## Building the paper

With Nix flakes enabled, run `make check` to rebuild and compare
the PDF byte for byte. Run `make update` to replace it.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Two-Batch Recovery of Projective Line Records at the Unique Decoding Radius*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
