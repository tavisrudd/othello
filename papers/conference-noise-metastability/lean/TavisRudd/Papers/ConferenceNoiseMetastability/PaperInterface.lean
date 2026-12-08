import TavisRudd.Papers.ConferenceNoiseMetastability.OrderTenMatrix

/-!
# Reviewer-facing paper interface

Imports every module whose theorems are registered as reviewer terminals for
*Noise Chooses Six States: Barrierless Switching of Ten Kuramoto Oscillators*.

`OrderTenMatrix` proves six integer identities for the order-ten signed
symmetric conference matrix `C` and its six binary `+3` eigenvectors: zero
diagonal, symmetry, `C^2 = 9 I_10`, the eigenvector relations, the Gram
identity `12 I_6 - 2 J_6`, and the outer-product identity `6 I_10 + 2 C`. These
are setup identities used in the proof of the manuscript's ground-state graph
theorem; no theorem statement of the manuscript is formalized by them.

Scope and trust boundary: every imported theorem is checked by Lean kernel
reduction (`decide`) over `Fin 10` and `Fin 6`, and depends only on the axioms
`propext` and `Quot.sound`. Complex phases, the Kuramoto energy, the
ground-state circles, and the manuscript's analytic and stochastic results are
not formalized.
-/
