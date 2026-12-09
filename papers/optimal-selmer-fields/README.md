# Optimal Fields for Signed-Permutation Selmer Representations

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24989954-blue.svg)](https://doi.org/10.5281/zenodo.24989954) · Originally published 2026-12-08 ([10.5281/zenodo.24989955](https://doi.org/10.5281/zenodo.24989955))

Tavis Rudd · December 2026

[Manuscript (PDF)](optimal_selmer_fields.pdf) · [TeX source](optimal_selmer_fields.tex) · [Verification script](verify_optimal.py)

**We prove that for a full signed-permutation Galois representation with coordinate permutation group $`H`$, the minimum extension degree over the base number field realizing at least $`r`$ invariant dimensions is $`2^r`$ times the least index of a pointwise stabilizer of $`r`$ coordinates in $`H`$, attained by the compositum of $`r`$ signed coordinate fields.**

Neither linear combinations of basis vectors nor extensions outside the splitting field can improve on this minimum, whereas any Galois extension realizing even a single nonzero invariant in a transitive layer must contain the entire splitting field. For the faithful preimage $`H_n \le \mathrm{PGL}_2(\mathbf Z/3^n\mathbf Z)`$ of the mod-3 Borel subgroup (of order $`2 \cdot 3^{3n-2}`$, acting on $`\mathbf Z/3^n\mathbf Z`$), we prove the exact closed formula

$$m_n(r) = 2^{r+1} 3^{n + s - 1 + \max(0,\, 2s - n - 1 - \epsilon)} \qquad (2 \le r \le 3^n),$$

where $`s = \lceil \log_3 r \rceil`$ and $`\epsilon = 1`$ if $`r \le 2 \cdot 3^{s-1}`$ and $`0`$ otherwise, with $`m_n(0) = 1`$ and $`m_n(1) = 2 \cdot 3^n`$. We also prove an exact minimum $`4 N_+ N_-`$ for realizing one invariant dimension in each of two invariant subsets of sizes $`N_+, N_-`$ under a jointly transitive action ($`4 \cdot 3^{2n}`$ when $`N_+ = N_- = 3^n`$). All group-theoretic theorems are unconditional. As a conditional arithmetic application to a 3-isogeny tower of symmetric-fifth Fano cycles (where periodic realization at $`3 \mid n`$ is conditional on a finite-field detector and Galois-image input), these optima yield symmetric-fifth Bloch–Kato Selmer rank lower bounds $`\ge r + 2`$ over explicit extensions $`L/\mathbf Q`$ with solvable normal closure and degree $`[L : \mathbf Q] \le (27/4)\, 2^r r^3`$ for $`r \ge 2`$ (the constant $`27/4`$ is sharp for this construction, attained at $`r = 2`$). Minimality holds for realizing invariant dimensions inside the specified signed-permutation representation, not for the least degree achieving a given rank in the entire Selmer group.

## Verification

| Claim | Status | How to check |
| --- | --- | --- |
| Optimality of coordinate fields (Theorem 1.1), invariant-subset version (Proposition 1.2), Galois obstruction (Corollary 1.3), three-point stabilizer formula (Lemma 2.1), exact capacity and closed formula (Lemma 3.1, Theorem 3.2), two-sided block minimum (Corollary 5.1) | proved unconditionally in the manuscript for all $`n, r`$ | reading |
| Direct permutation-enumeration minima via full intersection closure for all 120 nonzero ranks across $`n = 1, 2, 3, 4`$; exhaustive subset checks for $`n \le 2`$; all 98 subgroups of the order-48 signed group at $`n = 1`$; 290 capacity transition cases ($`r \ge 2`$) through $`n = 10`$; sharp ratio check $`\le 27/4`$ for $`2 \le r \le 729`$ | exact computation (Python 3 standard library) | `make check` |
| Conditional Selmer rank lower bounds (Corollaries 4.1 and 4.3) | conditional on explicit Galois-image and Selmer-embedding hypotheses; imports the rank-2 seed of `176c2` | manuscript Section 4 |
| Statement map, import and evidence registries, ledes, disclosures, vocabulary | source consistency only, no mathematics | `make check` |

Run from this directory with Python 3.10 or newer:

```sh
make check
```

`replay.sh` verifies `SHA256SUMS`, reruns `verify_optimal.py` in a temporary directory, and compares `results/minima_through_n6.csv` and `results/certificate.json` byte for byte; `check-claims.py` checks the formal-annotation map and registries. Build the PDF with `make manuscript`.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and Anthropic Claude. Under the author's direction, the systems assisted with proof exploration, literature research, exact computation, verification, and manuscript drafting and revision. The author checked the resulting arguments, computations, code, and cited sources, reviewed and edited all AI-assisted material, and assumes responsibility for all content. Exact computations used Python.

## Citation

Tavis Rudd, *Optimal Fields for Signed-Permutation Selmer Representations*, December 2026, DOI
[10.5281/zenodo.24989954](https://doi.org/10.5281/zenodo.24989954). The repository
is `tavisrudd/optimal-selmer-fields` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
