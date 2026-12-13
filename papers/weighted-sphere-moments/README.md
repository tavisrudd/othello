# Survival of Singularities in Weighted Sample Skewness

Tavis Rudd · December 2026

[Manuscript (PDF)](main.pdf) · [TeX source](main.tex) · [Build](#build)

We prove that every critical value of the weighted cubic on a centered unit sphere is a singularity of its density. This is the law of standardized skewness for independent Gaussian measurements of a common mean with known relative precisions. As n varies, two contributions at a shared height can cancel for any prescribed positive odd number of successive orders before a term survives. We separate the oscillations of a product of Airy functions on three rays and transfer their multiplicities to the sphere. These multiplicities determine the least differential order of the characteristic function and the least recurrence width of the even moments. Despite generically exponential width, the first n − 1 nonconstant even moments determine the n weights, with quasi-linear arithmetic in both directions.

## Five laboratories

Give five laboratories relative precisions 3, 1, 1, 1 and 10. The first laboratory alone has the same precision as the three unit laboratories together. The two configurations give the same skewness height, $10/\sqrt{39}$. Their leading terms cancel. The next two contributions point the same way in ratio 99 to 31. The density has one continuous derivative there and fails to have two.

The sphere uses normalized precisions as weights and the weighted root mean square as divisor. Unequal weighting of identically distributed errors generally gives another law. The recovery algorithm assumes exact moments and returns a polynomial with the weights as roots, including multiplicities.

## Build

With Nix and flakes enabled, run `make check` to rebuild in a temporary directory and compare the PDF byte for byte. Run `make update` to regenerate the tracked PDF.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Survival of Singularities in Weighted Sample Skewness*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
