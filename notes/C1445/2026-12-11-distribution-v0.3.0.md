# C1445 · skewness-distribution v0.3.0

11 December 2026 local · working notes. Tavis selected the second six-observation period, scalar lattice and K3 tube-index theorem. No comparison with a second K3, no five-sample evaluation, no algorithms or application package. The Ergodis coordination stays separate. This release uses the existing concept DOI 10.5281/zenodo.25112671.

## Publication verified

Released on GitHub at 2026-12-12 06:30:56 UTC. Zenodo has v0.1.0, v0.2.0 and v0.3.0. The concept DOI now resolves to v0.3.0, DOI 10.5281/zenodo.25114448. Verified archive MD5 24b78eb919073db863148262afbec08b, directory suffix ed9d71a, exact path set and all 25 files byte for byte against git objects at the local tag. No public metadata change needed.

## Mathematical scope

Theorem 10.1 compares the two integrals by evaluating the same alternating path integral around five critical values and at infinity. The ratio is independent of skewness-k3. Its Theorem 1.1 then gives the absolute value with prefactor $1/(16\sqrt3)$. Theorem 11.1 identifies the integral index, signs up to choice of orthogonal basis and half-sum class. Corollary 11.2 treats all integral tube periods, a group of scalars, without claiming that the full homology has rank two.

## Source checks

- Local papers/skewness-k3/main.tex, Theorem 1.1, and real.tex, §2. Verified the divisor-six normalization, $3p_2(Y)=Q$ in the complexified quadratic coordinates and the five frame blowup. The imported absolute evaluation does not enter the ratio or index proof.
- Dolgachev, arXiv:1604.02567v3, partial, §3 Proposition 3 and Example 4, Theorem 1, SHA-256 `0bc06f72c3b3f09be0911078b6c65d4350b5ea6e59ad59bb60a1145d5a85ffc9`. The Segre section and the five-node identification have direct precedents.
- Hashimoto, arXiv:0904.0072v1, partial, Proposition 3.1 and Theorem 4.15, $t_4$ entries, SHA-256 `8c31ee0b1eb968f0c5a30d5baf69054164922638df8976d3c6f0ac0d4f807c90`. Use $(20:-13)$ with Gram matrix $\operatorname{diag}(6,20)$. See the earlier depth record in editorial-evidence.md. No claim of priority. A dedicated search for the period identity and integral indices remains open.

## Mystery ledger · ej + tt

1. Settled. The index in the radical and the absolute normalization of the two generators follow simultaneously by covolume and the shortest vector. Equality of complex period lines alone would not fix the index.
2. Settled. Beyond the sign cycles, all scalar tube periods arise from the dual transcendental lattice by unimodularity. Their quotient by the sign period lattice is cyclic of order 60. The two inclusions have indices 2 and 60 with product 120, as required by the discriminant. The column entries $6,-3,10$ have gcd one, which distinguishes cyclicity from an order count.
3. Open outside the deposit. No map to a separate elliptic model is inferred from proportional periods. An explicit correspondence and the effect on forms would be needed for that question.

## Preparation record

- Released comparison Q was the verified v0.2.0 PDF (SHA-256 `409f20e1c0f4bdcf31d2a20d86111a9112c650ef763aceefe7ee092bfdada364`). R, 30 pages (`e7f3f40514515b20205ae3f6c20ab975879a72174dc4169e53d5b2c8ac91c9df`), included both period proofs and the corollary. The later typesetting clarifies basis choices, isolates signs in the translation and distinguishes the slope solutions. Inspected rendered pages and the revised §§10–11 and references. No numerical or formal proof claims.
- Source `b428c6651`, local standalone `ed9d71a`. Source `make update` and `make check` passed. Inspected 22 export paths, no verification SHA256SUMS, zero audit findings. Explicitly compared unchanged TeX and README disclosure against conference-noise-metastability and sym5-griffiths-density and checked the metadata/portfolio abstract against the README. The 25-file standalone export digest was `8badf36e04d6455be4dc09658546edc87170082b21b498b46997dfe83018f53f`. Clean standalone `make check` reproduced the PDF (`b0d825883a3bac258f6109626e53902bffab3c1dcb6fe65072ff99076cf52ed1`).
- The adjacent differential-equations reader clearly preferred R and recommended minor revision. Verified loop orientation, composition law, growth at all punctures, determinant arithmetic and covolume. Q was marginally easier overall. Keep a direct §4 to §10 reading route, a meridian diagram and more explanation of the basepoint correction for later editing. The reader did not reverify the imported K3 classification or Gamma evaluation.
- The specialist preferred R with 95% confidence, recommending minor revision. Independently checked the Hashimoto and Dolgachev inputs, frame map, sign restriction, torsion, path integral, half-class and Smith invariants. Retain a three-lattice display and distinct operator and integral symbols for a later revision. No mathematical defect identified by either cold reader. Author review remains his own.
- Reverified the same manifest after the clean build, checked identical PDF bytes and created local lightweight tag `v0.3.0`. Portfolio summary synced at `b53fe8a`. No push, release or deposit by the assistant.
