# C1375 cold referee read 1 (Fable, fresh context), 2026-12-06

sym5-griffiths-density at 474040347. Recorded by the supervisor (condensed; all
major and minor comments kept). Replays: fast replay passes; slow detector
replay passes (3m40s, (0,6), all controls); check-claims passes (25/15/3).
Reader's scratch: /tmp/claude-1000/s/765354275704/scratchpad/{ref,p653,p653z,sign,sign2}.py
(not committed). Independent recomputation of all finite data agrees.

Recommendation: major revision; acceptance contingent on sym5-fano-selmer being
refereed and accepted first. No error threatening the main theorems; two
one-line repairs (minor 1, 2).

## Significance (reader)
New: certificate formalism; uniform torsion bound + integral amplification;
Chebotarev propagation incl. sibling sign via auxiliary character ψ′ (most
original). Standard: Clifford–Mackey, Hodge argument, spreading out, local H^1,
sieve; Prop 3.6 = crater of a 3-isogeny volcano (cite Kohel, Fouquet–Morain,
Sutherland). Density one correct as stated; understated: works over any number
field with F_v = Q_p; j-statement intrinsic (additive potentially good reduction
curves also covered); non-effective (no second prime exhibited; S_0, Q_c not
computed) — say in abstract.

## Major
M1 Dependence on unrefereed sym5-fano-selmer (Thm 3.2, Prop 3.9); recomputation
   checks arithmetic only; ideally a direct evaluation of λ_23(B̄) from its
   definition (as control K4 does elsewhere).
M2 Sibling sign has (apparently) a closed form. Transport character = quadratic
   twist class of c6/c4 = -36(x-5)(x^2-486x-19683)/(x+243) on E-models; norm over
   the two conjugate roots of Q_J with Π(x_i+243) = 3^15 J, Π(x_i-5) = Q_J(5),
   Π(x_i^2-486x_i-19683) = -3^27 (J-1728)^2 gives: for J ≠ 0, 1728 with exactly
   two F_p-roots x1, x2 of Q̄_J, sibling trace over F_{p^2} is ς·(a^2-2p) with
   ς = (5·J·(J - J_1(5)) / p) · sgn(a(R_{x1}) a(R_{x2})), J_1(5) = 2^14·31^3/5^3.
   Condition (5) is ς = -1 with J = J_1(w̄), {x1,x2} = {w̄, 729/ū}. Verified by
   reader against brute force in all 128 admissible cases for p = 11, 17, 23, 29,
   41, 47, 53, 59, 71, and at 23 (ς = -1), 653 (ς = +1). Sketch, not proof. If
   right: prove it; replaces F_{p^2} count by a Legendre symbol, explains t = 5,
   makes M′ explicit; analogue of Shnidman–Sweeting Lemma 13.5.
M3 Open Problem 1 at 653 decided negative: 653 ≡ 5 mod 12 (condition (1) as
   written fails, see minor 4); w̄ = 468 period 20, predecessor 204, siblings
   427707 = p^2+1-(a^2-2p) points: condition (5) fails; same at residue 642 of
   z = -11 (source of A), predecessor 590. Report this; open question is a prime
   outside {23, 97, 653}.
M4 Positioning: very general curves via specialization of the tower (over C
   adds nothing for very general E; content is arithmetic); Griff^3(E^5) already
   infinite-dimensional for S–S curves via Z ↦ Z × E × pt; S–S family thin;
   missing refs (Ceresa, Clemens, Voisin, Gross–Schoen, Schoen E^3, BDP,
   Gao–Zhang, Hain, Kerr–Tayou, ShnidmanSweetingFamilies — in bib, uncited,
   positive proportion); more on Buhler–Schoen–Top; ELS "uses Chebotarev" needs
   a pinpoint; secondary-only pinpoints (Jannsen 3.23, Altman–Kleiman 4.2,
   BLR §1.2 Prop 8, SGA 4½ Cycle §2) to be checked.
M5 Non-effectivity in the abstract.
M6 Notation overload (B, k, m, c, M, F, κ, D, u, τ, a) and status register
   ("We prove" vs "Assume the certificate"): choose one; title add "over Q".
   §3.3 as numbered Setup. Remove references to non-public notes/C1375 material
   from appendix, verification/README, claim-ledger, literature-audit.

## Minor
1 Lemma 2.3: need H^1(L,V) = 0 for the isomorphism onto H^1(L,T), or weaken.
2 Thm 4.2 "likewise for its class": use Lemma 2.1 with ψ∘[ε(g)]
  (Sym^5(-1) = -1), or state Lemma 2.2 over any field.
3 Lemma 2.5: cite Fulton for specialization.
4 §3.2 / Def 4.1(1): p ≡ 11 mod 12 redundant phrasing; p ≡ 3 mod 4 only
  excludes j ≡ 1728; replace by "no curve in the isogeny class has j = 1728"
  (automatic for odd a) — admits primes like 653.
5 §3.3: n >= 1 in Lemma 3.7; G_{K_m} = Stab uses J_3(t_j) ≠ 0, 1728.
6 a is trace of R_t̄ vs R_w̄: only a^2 matters.
7 After Def 4.1: "F_p-isogenous to R_w̄ or to its quadratic twist".
8 Thm 1.2(1)/abstract: additive potentially good reduction curves also covered.
9 Thm 1.3: AJ injectivity sentence (multiplicity-free semisimple).
10 Thm 4.2: k is period and field.
11 Lemma 5.2(1): constants depend on 𝒬; per-coset error.
12 §6: φ any Frobenius lift at 𝔔; Chebotarev on its class.
13 Lemma 6.2: both markings at the same degree-one prime; "w admissible".
14 §2.2: "in k̄"; Φ_s leading coefficient proved where (identities.py).
15 §2.3: detector local factorization from Step 7 of a proof: reprove here.
16 §5: returns to 13 also satisfy (5); excluded because H^1(Q_23,T) = 0.
17 LMFDB labels. 18 Appendix: program count; drop or ship the Ergodis replay.
19 refs: ShnidmanSweetingFamilies unused; RuddSelmer pin vs mirror HEAD.
20 Proof Thm 1.1: "for every finite 𝒬". 21 Prop 3.6: cycle = class-group orbit
  of a prime above 3 (period h(-83) = 3 at 23).
