# Optimal Fields for Signed-Permutation Selmer Representations

Tavis Rudd · December 2026

[Manuscript (PDF)](optimal_selmer_fields.pdf) · [TeX source](optimal_selmer_fields.tex) · [Verification script](verify_optimal.py)

**We prove that for a full signed-permutation Galois representation with coordinate permutation group $`H`$, the minimum extension degree over the base number field realizing at least $`r`$ invariant dimensions is $`2^r`$ times the least index of a pointwise stabilizer of $`r`$ coordinates in $`H`$, attained by the compositum of $`r`$ signed coordinate fields.**

Neither linear combinations of basis vectors nor extensions outside the splitting field can improve on this minimum, whereas any Galois extension realizing even a single nonzero invariant in a transitive layer must contain the entire splitting field. For the faithful congruence-Borel path group $`H_n`$ of order $`2 \cdot 3^{3n-2}`$ acting on $`\mathbf Z/3^n\mathbf Z`$, we prove the exact closed formula

$$m_n(r) = 2^{r+1} 3^{n + s - 1 + \max(0,\, 2s - n - 1 - \epsilon)} \qquad (2 \le r \le 3^n),$$

where $`s = \lceil \log_3 r \rceil`$ and $`\epsilon = 1`$ if $`r \le 2 \cdot 3^{s-1}`$ and $`0`$ otherwise, with $`m_n(0) = 1`$ and $`m_n(1) = 2 \cdot 3^n`$. We also prove an exact minimum $`4 \cdot 3^{2n}`$ for realizing one invariant dimension in each block of a jointly transitive two-sided signed-permutation action. Under explicit geometric realization and Galois-descent hypotheses for a 3-isogeny tower, these group-theoretic optima yield conditional symmetric-fifth Selmer rank lower bounds over finite extensions with solvable normal closure of degree less than $`4374 \cdot 2^r r^3`$ for $`r \ge 2`$. Minimality holds for realizing invariant dimensions inside the specified signed-permutation representation, not for the least degree achieving a given rank in the entire Selmer group.

## Verification

| Claim | Status | How to check |
| --- | --- | --- |
| Optimality of coordinate fields (Theorem 1.1), Galois obstruction (Corollary 1.3), three-point stabilizer formula (Lemma 2.1), exact capacity and closed formula (Lemma 3.1, Theorem 3.2), two-sided block minimum (Theorem 5.1) | proved in the manuscript for all $`n, r`$ | reading |
| Direct permutation-enumeration minima for all 120 nonzero ranks across $`n = 1, 2, 3, 4`$; exhaustive subset checks for $`n \le 2`$; all 98 subgroups of the order-48 signed group at $`n = 1`$; 300 capacity transition cases through $`n = 10`$ | exact computation (Python 3 standard library) | `make check` |
| Conditional Selmer rank lower bounds (Corollaries 4.1 and 4.3) | conditional on explicit geometric realization and Galois-descent hypotheses | manuscript Section 4 |

Run from this directory with Python 3.10 or newer:

```sh
make check
```

`replay.sh` verifies `SHA256SUMS`, reruns `verify_optimal.py` in a temporary directory, and compares `results/minima_through_n6.csv` and `results/certificate.json` byte for byte. Build the PDF with `make manuscript`.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and Anthropic Claude. Under the author's direction, the systems assisted with proof exploration, literature research, exact computation, verification, and manuscript drafting and revision. The author checked the resulting arguments, computations, code, and cited sources, reviewed and edited all AI-assisted material, and assumes responsibility for all content. Exact computations used Python.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
