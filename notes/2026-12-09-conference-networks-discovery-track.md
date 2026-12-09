# conference-networks discovery track

**Lane**: `conference-networks`

Append-only companion log for incidental observations in the `conference-networks` lane, per
`notes/discovery-track-conventions.md`. Entries are leads, not commitments.

### 2026-12-09 — Squaring gives a complex structure that anticommutes with the golden operator

**Provenance:** C1414, while reading Rauschning–Slodowy, *An Aspect of Icosahedral Symmetry*,
Canad. Math. Bull. 45 (2002), §2 p. 689 and §3 Remark (3) p. 692 (litcache key
`10.4153/CMB-2002-061-6`, sha256 `6836b6e3…`), next to the C1414 check that squaring transports
their adjacency operator on one order-five class to minus the operator on the other class
(`notes/C1414/c1414_slodowy_signswap.py`).
**Was I looking for this?:** no — the audit question was only whether squaring sends `B` to `-B`.
**Observed / musing:** On the 12-dimensional `S5`-module `F(C~,Q)^-` (inversion-odd functions on
all 24 five-cycles), squaring `s` satisfies `s^2 = -1` (their p. 689 remark). If the sign swap holds
for both classes (it does by the same argument, since `s` maps `C'` back to `C`), then
`Delta~ = Delta_C (+) Delta_C'` satisfies `s Delta~ = -Delta~ s`, `Delta~^2 = 5`, `s^2 = -1`. The pair
generates the quaternion algebra `(5,-1)_Q`, which is split (`2^2 - 5*1^2 = -1`), so it is `M_2(Q)`.
That is consistent with their decomposition `F(C~,Q)^- = (6) + (6)` and gives it a canonical
`M_2(Q)`-module structure.
**Why it may matter / strongest question:** For conference matrices of order `n` with `n-1` a
non-square, does an analogous anticommuting involution (outer action or a power map) always pair
`B` with `-B` into a split or non-split quaternion algebra `(n-1, -1)`, and does the split/non-split
dichotomy mirror the mod-8 `F_4` / `F_2 x F_2` dichotomy of `chordal-conference-reconstruction`?
**Evidence:** REASONED (order 6 only; no computation beyond the sign-swap check).
**Status:** open lead

### 2026-12-09 — MSK's strict jammed families come from the same regular two-graphs as C1415 extraction E1

**Provenance:** C1415, while checking the Paley claim in Marvel–Strogatz–Kleinberg, *Energy
landscape of social balance* (arXiv:0906.2893, litcache key `arXiv:0906.2893`, sha256
`170857a9…2a377`), p. 3. This is the paragraph after the Paley proof, citing Seidel [12] and [13].
**Was I looking for this?:** no. The audit question was only whether the order-6 and order-10
Paley signings are zero-energy jammed states.
**Observed / musing:** MSK say that two-graph constructions (bilinear forms mod 2, projective
planes) give infinite families of *strict* jammed states with U → 0⁻. The non-conference
regular two-graphs (for example the order-16 one used in C1415's extraction E1) would then be
three things at once: strict jammed states of the discrete energy, constant-modulus equilibria
of the projected structural-balance flow, and (if pair-transitive) couplings for which
equilibrium correlations lie in span{I, S}.
**Structural mechanism:** two Seidel eigenvalues (S² ∈ span{I, S}) with constant-modulus
entries.
**Predicted siblings:** discrete social balance: strict (not weak) jamming exactly when
ρ₁ + ρ₂ ≠ 0. Continuous flow: the universal E1 spectrum. Phase oscillators with coupling S:
ground states in the top eigenspace with the binary-vector / regular-graph correspondence as at
Paley.
**Discriminator / falsifier:** check whether the order-16 regular two-graph signing is strictly
jammed in MSK's sense (every edge flip raises U), and whether MSK's [12] construction is the
symplectic regular two-graph.
**Evidence:** REASONED (MSK text read; jamming of the order-16 signing not checked)
**Status:** open lead
