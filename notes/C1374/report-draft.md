# C1374 drafting report (Claude sub-agent, 2026-12-06), commit 7cca1ee83

Recorded by the supervisor from the sub-agent's final report (sub-agents cannot
write report files here).

## Changes
- thm:tower (label kept) is now the exact Galois-module theorem: conjugates of
  beta_n span an absolutely irreducible copy of U_n = Ind_{G_{K_n}}^{G_Q} eps_n in
  Pi Griff^3; AJ injective on it; Q_7-span of AJ images is U_n ⊗ Q_7; stabilizer
  G_{F_n}; [K_n:Q] = 3^n, [F_n:K_n] = 2; equivariant embedding Q ⊕ ⊕ U_{3j},
  injective after base change to C.
- New: lem:amplification (character-orbit; with a coset condition gives Ind),
  lem:regular, lem:sign, lem:separation (Frobenius at 23: 3 vs 3 returning,
  37 vs -37 sibling), lem:lower-power-aj.
- Corollaries: cor:independence (old theorem), cor:lower-powers (old prop),
  cor:shapiro, cor:multiquadratic (2^{2·3^{n-1}} <= [L_n:M_n] <= 2^{3^n}),
  rem:bloch-kato (conditional; unramified away from 7, crystalline at 7).
- Removed: prop:moving with fields D, L; eq:local-pair; H^1-vanishing clause of
  lem:sibling (493-point count kept as trace 37); the 567-point twist paragraph
  (two-line pointer kept).

## Gaps in verified-argument.md, fixed in the paper
- Sign action proved at Chow level (seesaw: Gamma_{[-1]} ∘ pi_1 = -pi_1, so
  Pi ∘ [-1]^{x5}_* = -Pi), needed to match the Griffiths span with the AJ span.
- L fixed as L_n = M_n · (normal closure of F_n) so Gal(L_n/M_n) is a 2-group.
- Schur–Zassenhaus replaced by the elementary lift tau = g^{3^n+1}.
- Base change Qbar -> C proved injective on the whole summand.
- Bloch–Kato remark stated over K_n.

## Checks
- `run-quiet "make -C papers/sym5-griffiths-tower"`: exit 0, no warnings, 21 pp.
- `run-quiet "make -C papers/sym5-griffiths-tower release-check"`: exit 0;
  arithmetic replay verified; claim checker 22 statements, 12 imports; fresh
  PDF byte-identical to tracked.

## Open
1. Title kept (now names a corollary); candidate "Induced Galois
   Representations in the Griffiths Group of the Fifth Power of an Elliptic
   Curve".
2. New imports Mumford §5 (seesaw) and Serre–Tate Thm 1 pinpoints unchecked.
3. No novelty check on induced structure / exact field / multiquadratic bound.
4. evidence.json and verification/README.md still describe mod-7 sibling checks
   tower23.py performs, no longer relied on.
5. Selmer membership of the Shapiro classes open (ramified eps_n primes).
