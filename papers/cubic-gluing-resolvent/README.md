# The Discriminant Resolvent of the A₅-Cubic Pencil

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.22051120-blue.svg)](https://doi.org/10.5281/zenodo.22051120) · Originally published 2026-08-22 ([10.5281/zenodo.22051121](https://doi.org/10.5281/zenodo.22051121))

Tavis Rudd · August 2026

[Manuscript (PDF)](https://tavisrudd.github.io/cubic-gluing-resolvent/cubic_gluing_resolvent.pdf) · [TeX source](cubic_gluing_resolvent.tex)

**We identify the five-sheet packet of stable principal gluing kernels on the nonstandard A₅-invariant pencil of cubic threefolds, three rational sheets and two golden ones, with the root and discriminant resolvents of the ordered two-torsion torsor on its elliptic norm axis.**

With T = 81t² for the signed cubic parameter t, the norm-axis period is j = (T + 27)(T + 3)³/T, the root and sign resolvents are X₀(6) and r² = T, and their common Galois closure belongs to Γ₀(3) ∩ Γ(2). On the signed cubic line the sign cover splits and the root cover becomes a cyclic A₃-splitting cover, ramified exactly over the fibres with five A₂-points. The paper also separates the modular cusps from the other cubic degenerations and identifies the chordal hyperelliptic limit with an elliptic fifth power at the same modular value.

## Verification

Run the complete local check with:

```sh
make check
```

The target replays exact symbolic and finite-group certificates, verifies
their SHA-256 manifest, builds the PDF, and rejects TeX warnings.  The
geometric identifications and polarization argument are proved in the text;
the scripts check only the explicit algebra, orbit ranks, and subgroup
enumeration stated in their headers.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with proof
exploration, literature research, exact computation, verification, and
manuscript drafting and revision. The author checked the resulting arguments,
computations, code, and cited sources, reviewed and edited all AI-assisted
material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *The Discriminant Resolvent of the A₅-Cubic Pencil*, August 2026, DOI
[10.5281/zenodo.22051120](https://doi.org/10.5281/zenodo.22051120). The repository
is `tavisrudd/cubic-gluing-resolvent` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
