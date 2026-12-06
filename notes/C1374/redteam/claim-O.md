# Red team round 2: claim O (Chebotarev route to density one)

Fable sub-agent, 2026-12-06; recorded by the supervisor (condensed, verdicts
kept). PARI used (ergodis not on PATH; ~/src/ergodis-dev docs only). Scratch
(not committed; re-derive in a tracked bundle before paper use):
/tmp/claude-1000/s/765354275704/scratchpad/o/{sib.gp,sib.out}.

Verdict: holds with repairs; no broken step. Proves density one conditional
on the single detector value at 23, claim A, and the claim B tower.

1. Detector factors through c = cl(B) mod 7: holds. Companion Thm 3.2(1):
   Λ_p factors through H^1(Q,T') ⊗ k; Step 7 defines Λ_p via a|_{F_p} mod 7.
   So loc_23 c ≠ 0 (inflation injective).
2. Finite extension and Frobenius criterion: holds. Q_c finite Galois,
   unramified outside 2, 7, 11 (tower adds 3); loc_p c = class of
   c(Frob_p) in (T/7T)/(Frob_p - 1), well defined on the conjugacy class.
3. Specialization at p: holds with repair. lem:return goes through for p
   outside a finite set S (p ∤ 2·3·7·11, √w in F_p, smooth V_{±s̄}, separable
   Φ_s, unit scalars, incidence open meets special fibre; e.g. exclude 5, 37,
   29, 2, 7). S not effective without computing discriminant/incidence loci.
   Residue condition "j(E') ≡ j(E) mod p" correct and sufficient (four simple
   roots of J_3(t) = j mod p; Hensel at w̄). No twist condition. Strengthening:
   any j(E') ≡ J_3(t̄) with t̄ on the forward cycle of w̄ (k(p) residues).
4. Periodicity: holds. p ≡ 2 mod 3, 3 | a_p: eigenvalues 1, -1 mod 3;
   a_p^2 - 4p ≡ 1 mod 3 so 3 ∤ [O:Z[π]], pure crater; unique rational forward
   root; forward map a permutation. Checked for all 62 such p < 700 (periods
   2–50).
5. Sibling twist as Frobenius condition: holds with repair. u is a root of
   J_3(u) = J_1(w), u ≠ -11; its field is in Q(E_w[3]), siblings in a
   9-division field: adjoin the Galois closure of F(√Δ'), F = Q(u, t').
   With Frob_P = Frob_𝔔 = φ (𝔔 | 23): tr_{F_{p^2}}(R̄_{t̄'}) = ε'(φ^2)(a_p^2 - 2p),
   ε'(φ^2) = -1 from 23. The sign is a real condition: among the 62 primes it
   is -1 at 38, +1 at 24; 653 matches 23 in a_p, p mod 7, √-11, p mod 3 yet
   has sign +1 (mod-3/mod-7 data alone do not suffice). 59 reproduces N.
6. Separation at depth: holds; period k(p) selects returning depths
   n ≡ n_0(c) mod k; no parity issue.
7. 3-adic image and torsion bound: holds. Serre over Q(t') suffices; claim A
   needs n >= 2; RSZB not needed (adjoin Q(E[27]) for a uniform level 27).
   Keep "non-CM" in the per-prime statement (class-number argument was
   23-specific); harmless for density.
8. Sieve: holds. δ_p = (p-1)/(p^2(1 - p^{-10})); CRT exact for finite sets;
   Σ 1/p over P diverges, so natural density 1, by naive height and by
   j-height (1/(p+1)). Not conductor/discriminant.
9. Literature: not found pre-empted (one web search + earlier report);
   MathSciNet / forward-citation gate still open.

## Overstatements
- Supersedes round 1's "density one not reachable by this mechanism".
- Density one rests entirely on the single mod-7 value at 23 (unrefereed,
  computer-assisted, not replayed here).
- P non-explicit: S unknown; Chebotarev density <= 1/|Gal|, uncomputed.
- No trivial summand, no G_Q structure for E'; only G_{K_*}-irreducibles of
  dimension 3^n for n in one class mod k(p), non-effective c.
- The sibling sign -1 at 23 is a computed fact with no structural reason;
  had it been +1, the mechanism fails for the whole class.

## Theorem proved (conditional)
E = 176c2, w = -729/11, c = cl(B) mod 7, M = compositum of Q_c, Q(√-11),
Q(ζ_3) and the Galois closure of Q(u, t', √Δ'); M unramified at 23. There is a
finite S such that for every prime p ∉ S with Frob_p in the class of Frob_23
in Gal(M/Q): every non-CM E' over Q (or over a number field with a place of
completion Q_p) with j(E') p-integral and j(E') ≡ j(E) mod p has
Pi_{Sym^5} Griff^3(E'^5)_Q infinite-dimensional over Qbar and C. Hence
elliptic curves over Q with this property have natural density 1 (naive height
on minimal (A,B); j-height). Conditional on Λ_23(cl B) ≠ 0 (companion Thm 3.2,
Prop 3.9), claim A, and the claim B tower with its repairs.
