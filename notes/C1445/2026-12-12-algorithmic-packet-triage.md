# C1445 · Algorithmic research packet · private triage

12 December 2026. Keep the algorithms private for the coordinated Ergodis release. No change to `skewness-distribution`. This intake records candidates and tests. No priority verdict or new paper allocation.

## Decision

**Start with C1449.** If the conjecture survives, a scalar recurrence remembers how many independent solutions share each nonzero frequency even when the observable has just one singular location there. That would explain exactly which coincidences lower the cost of the recurrence description. It would also let us reduce a counting problem to computing just its width. The fixed-target reductions in C1451 and the algorithm checks in C1453 can proceed independently.

The private C1445 note `2026-12-11-fast-weighted-moments.md` already gives the weighted sphere transform in both directions, generic width, recovery of normalized weights from n−1 even moments and a fast factored phasor prefix. The packet's principal addition is a candidate for **arbitrary positive phasor weights**. Its skewness results leave accidental cancellation open. The radio-frequency application in `2026-12-11-rf-moment-applications.md` still needs stability evidence.

| Order | Card | Deliverable and decisive check |
|---|---|---|
| 1 | C1449 | Audit A, C and B. Produce scalar eliminations in the two cases below, then check the formal lower bound. |
| 2 | C1451 | Check fixed-target hardness without A. Attach the stronger counting consequences only when their respective inputs survive. |
| 3 | C1453 | Verify bit costs, adjoints and approximation guarantees against independent oracles. This is the mathematics for Ergodis C1669. |
| 4 | C1450 | After C1449, test D for the minimal scalar Cauchy equation at odd n. Defer even resonance and global groups. |
| 5 | C1452 | Test finite cancellation for the whitened weighted sphere. First obtain an effective annihilator for its actual integration cycle. |

## What would change the verdict

For distinct positive scales $a_j$ of multiplicities $n_j$ set $D=\prod_j(n_j+1)$. Count vectors $0\le k_j\le n_j$ giving $\lambda=\sum_j(n_j-2k_j)a_j$ by $q_\lambda$. Repeated weights contribute occupation counts. Labelled subset counts give a different number. For $H=|\sum_i w_i e^{i\theta_i}|^2$ with independent uniform phases, C predicts minimum eventual shift span $(D-q_0)/2$ for the moments over $\mathbb C$.

| Weights | D | Balanced occupations | Positive frequencies | Predicted width |
|---|---:|---:|---:|---:|
| 3, 1, 1, 1, 10 | 16 | 0 | 7 | 8 |
| 1, 1, 2, 2, 4 | 18 | 2 | 5 | 8 |

- A must give full scalar order for the Bessel product, including rationally related scales. The packet uses this to promote an operator killing one physical solution to an operator killing every formal branch. Check the independence of the factors up to central twists.
- C requires a lower bound with multiplicities after conjugation and echelonization. A recurrence from the parity system supplies only an upper bound. B, survival of each nonzero frequency in the density, is a separate consequence of A and localization. C does not depend on B.
- D uses the same rank input. A residue calculation counts eigenvectors of a system. Check which survive scalar projection, especially the half-line boundary term and the fractional-power transform. C1451 needs D only on the odd tagged family at $\lambda=1/2$.
- The example $(3,1,1,1,10)/16$ offers a common control for C1449 and C1452. At mass $3/16$ there is one singleton and one triple. Their phases cancel at leading order. The reported $2/3$ correction uses unscaled phasor weights. The sphere needs its own calculation.

## Practical safeguards

1. The quarter-target padding leaves repeated entries after translation. Distinct near-equal weights apply to the balanced construction. With tags indexed from one, the odd construction has $c=2L\sum 3^i+4T-A$ and $c-\max b_{i,j}\ge L3^m-2A>0$ for $L>A$. This spells out distinctness even for one pair. For the balanced construction, handle zero padding difference separately. The counted function is the width **deficit** on distinct weights. Hardness of width itself requires C, even if only on those instances.
2. For the cluster dynamic program, rounding a numerical upper bound on a logarithm upward again can exceed one grid step. Try exact rational powers instead. For $0<\eta\le1$, choose $b=1+\eta/(2n)$ and the least integer $k$ with $b^k\ge s+1$ for a cluster of size $s$. Across at most $n$ clusters the inflation is at most $b^n\le e^{\eta/2}\le1+\eta$. Check bit cost and feasibility in C1453. A guarantee for the product converts to a width guarantee only under C and only within the certified cluster family.
3. The modular moments are nonnegative. For signed rational losses, clear denominators and require modulus greater than twice the absolute scaled gradient bound before centered recovery. Separate the finite-time Jacobi truncation estimate $2T^{4M}/(4M)!$ from roundoff when reconstructing the nodes. Nothing here establishes faster timings or stable inversion near collisions.

## Intake and replay

`algorithmic_research_packet.zip` SHA-256 `3be0209828aa05e967ea688485e3d4611b5ce473e982806c01d26ad43573e4f0`. The subdirectory `algorithmic-packet/` preserves the supplied Markdown, readme, script and expected output byte for byte. Omitted the duplicate TeX and PDF. From the Othello root run

```sh
cd notes/C1445/algorithmic-packet
sha256sum -c SHA256SUMS
python3 -I -B verify.py | cmp - verification.txt
```

Python 3.13.18 reproduced the same output directly from the ZIP and from the retained files. Python is needed to replay the supplied script exactly. This was a repeat of the supplied checks, with no independent implementation. It covers 64 seeded inputs across three reductions, one delayed phasor coefficient, seven examples of parity ranks and 24 schoolbook modular comparisons. It does not eliminate a scalar operator, certify minimality, test scalar monodromy or benchmark a fast transform. The relevant cards require independent checks before using these as research evidence.
