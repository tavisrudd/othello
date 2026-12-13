# Sharp Support Bounds for Offline and Streaming Softmax Attention

Tavis Rudd · December 2026

[Manuscript (PDF)](main.pdf) · [TeX source](main.tex) · [Build](#building-the-paper)

How many original key–value pairs must remain available to approximate
softmax attention uniformly over a ball of queries? We prove sharp
asymptotic bounds for two costs. Offline we count the pairs in the
final reweighted subset. In a stream we count the peak number still
eligible for that subset when deletion is irreversible. Both models
use one set of nonnegative weights for all queries.

Fix the key dimension $h$, value dimension $d$ and positive query radius.
For $N$ unit-ball keys, positive masses and values of diameter at most
one, put $L=\log(1/\varepsilon)$ and $R=(L/\log L)^h/h!$.
As the uniform error $\varepsilon$ tends to zero, the worst-case
offline and deterministic streaming costs are asymptotic to $\min(N,dR)$ and
$\min(N,(d+1)R)$ respectively, uniformly in $N$.
Offline one can preserve the ratio directly. In a stream a heavy
final arrival can expose the normalizing sum, even when the algorithm
remembers the entire history and chooses the weights at the end.
When values equal keys and diameter two is allowed, both costs
are asymptotic to $\min(N,R)$.

## What the bounds count

A summary returns original key–value pairs with new weights. A streaming
algorithm may remember the entire past and choose those weights after
the last arrival. It cannot select an evicted pair. The lower bound
counts the originals it must keep eligible, even with that freedom.

- [Irreversible selection](game.tex) gives a finite example with equal masses.
- [Offline support](finished.tex) uses cancellation between the numerator
  and denominator to preserve the answer directly.
- [Streaming retention](stream.tex) proves the cost of keeping enough
  choices for different endings and gives the success conditions for
  randomized algorithms.
- [Exact construction](construction.tex) treats dyadic data and separates
  the cost of building a summary from the cost of answering queries.

## Building the paper

With Nix flakes enabled, run `make check` in this directory to rebuild
in a temporary directory and compare the PDF byte for byte. Run
`make update` to regenerate the tracked PDF.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Sharp Support Bounds for Offline and Streaming Softmax Attention*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
