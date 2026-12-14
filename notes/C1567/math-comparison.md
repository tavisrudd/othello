# Referee report — sym5-fano-selmer

**Versions:** A (`003fbd07`) and B (`eb3927c8`).
**Recommendation:** No further required changes in the reviewed revisions.

### Contribution and significance

The manuscript constructs two Fano cycles giving an integral basis of the seven-adic Bloch–Kato Selmer lattice for the symmetric fifth power of \(176\mathrm{c}2\). It separately obtains analytic order two under either of two explicit hypotheses (Theorems 1.1–1.2). Combining geometric detection with an unconditional computer-assisted descent is a substantial contribution to arithmetic geometry. The novelty claims were not independently surveyed.

### Correctness and changed claims

- **Descent discriminant (§4.3, p. 23).** Using the stated inertia actions and conductor–discriminant formula, I recover the intermediate discriminant exponent triples \((20,15,12)\) and \((16,23,18)\) at \(2,7,11\). Proposition 4.14 then gives \((64,49,36)\) for \(M\), as claimed.
- **Equivariance (§§4.4, 7.1).** The stated points at \(65731\) are independent seven-torsion points. The basis rotation preserves the Weil pairing and sends coordinates to \((y,-x)\). B correctly restricts the computational claim to two controls and removes A’s misleading assertion of unit-row invariance.
- **Hecke separation (Corollary 4.21, Remark 4.23).** Dividing the printed enclosures gives error below \(8.317\times10^{-9}\), whereas \(1/22776299=4.3905\ldots\times10^{-8}\). B correctly uses separation from one. The argument requires no general spacing bound of that size.
- **Heights (§6.10, Problem 8.1).** The companion’s `green.tex` entries reproduce \(R=128422088.58607498\ldots\). Its period, cycles and arithmetic-degree convention agree. The wider enclosure in `analytic-enclosure.tex` supports relative agreement below \(5.08\times10^{-45}\) independently of central vanishing. Rationality and exact equality remain open.

### Major comments

No new logical obstruction identified. Route (P) explicitly retains Peng’s comparison assumption. Route (D) separately derives its comparison under stated inputs. I checked the delicate specialization argument in §6.8.5 (pp. 70–71). From \(xZ=0\), rational semisimplicity and integral torsion-freeness, the claimed \(C[Z]\cap ZC=0\) follows, and the exponent bound \(m-a-h_0\) follows correctly.

### Exposition and minor comments

B improves the distinction between conditional conclusions, exact arithmetic and numerical evidence. **M1 (minor, Table 7).** Include the discriminant alongside the relative-regulator certificate to match §4.3.

### Coverage and limits

Three-minute comparison of both PDFs, changed TeX, selected §6 arguments and supplied height TeX. Certificate attribution and actual control outputs remain independently unverified under the PDF/TeX evidence restriction. No expensive computations or external theorem checks were undertaken. The recommendation concerns this comparison pass alone.
