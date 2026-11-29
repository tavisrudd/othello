# Handoff: Projective Cap Achievement Game

**Lane**: `cap`

Updated: 2026-11-29.

## Goal

Determine whether `PG(2,q)` is P for every odd prime power `q`. In the
unrestricted escape formulation, every five-point arc must admit at least
one P-valued sixth point.

## Current state

C80 settled the universal conjecture negatively. The first player wins
on the empty PG(2,31) board by completing a regular pentad on move five.
Its 703 legal sixth moves all have a winning seventh. The independent
Rust replay checks all 8,120 eighth orbits across 23 seven-point targets.
The [counterexample report](../C80/report--unrestricted-counterexample.org)
contains the finite proof and exact replay commands. The [field-transfer
results](../C80/report--field-invariants.org) prove exact move growth under
field extension and a quadratic lower bound on the number of seven-point
templates for this kind of projective strategy.

The second player wins the empty PG(2,29) board. Two six-point targets
give a winning response to every one of the 702 legal fifths from a
frame. The [order-29 strategy](../C1298/report--empty-plane.org) covers
all ten five-arc types and certifies 1,080 fifth–sixth pairs. At the
regular pentad at least eleven sixths win. Its [fixed sixth](../C1297/report--fixed-six.org)
leaves exactly (q−5)(q−9) replies across the odd fields where the
pentad exists.

After this fixed sixth the first player loses with every one of 480
sevenths at 29 and wins with every one of 572 at 31. A seven-point
example with the same selected secants in both fields shows how future
moves change compatibility. [Field comparison](../C1299/report--field-flip.org)

From the empty board the second player wins in exactly 16 moves at 29
and the first player in exactly 17 at 31 when the loser delays. These
durations also hold after the regular pentad and its fixed sixth. A
common line preserves both optimal durations through move 16 and leaves
four immediate winning moves at 31. [Optimal finishes](../C1300/report--optimal-finish.org)

From the marked six at 31, every legal seventh and eighth preserves
the exact 17-move finish. A ninth move can reverse the winner. At 61,
a reachable 16-point arc leaves 292 legal moves and gives the second
player a permanent mirror strategy. The order-61 opening value remains open.
[Two-move classification and mirror proof](../C1301/report--seventh-and-eighth.org)

## Earlier approaches

The fixed-depth and local one-label routes are closed. Total
capacity-two overload `Ω` is the exact well-founded absorption
coordinate, and `B_cc` is the structural overload-zero P boundary.
The q23 defect-rank survivor `F_d` proves that growing-rank repair is
viable on the certified domain.

The q = 11 transport test falsifies uniform per-causal-move
certificate-exchange nonpacking already over `F_11`. For

```text
A = {(1,3),(5,2),(9,6),(10,1)}
o = (4,4)
h = (7,10),
```

both `o,h ∈ Def(A)`, while

```text
Def(A+o)   = ∅
Def(A+o+h) = {(0,5),(6,5)}.
```

The causal reply `h` was itself a shared old `B_small` certificate
for both new fibres. Selecting it consumes both certificate copies,
so one causal label necessarily branches. Primary bitmask and
independent affine-determinant replay agree.

The witness still has global cardinality surplus: seven old defect
labels disappear and only two genuinely new defects appear. Thus the
live proof object is global, not causal-local.

The first global edge proposal now passes that witness and all three retained
q23 replacement types.  Connect a new defect `z` to a consumed old label
`ell` when `z ell` contains a pre-exchange selected point.  On q11 the two
new fibres have degrees 3 and 2 and admit a distinct matching that avoids the
shared causal reply; the q23 type-I/II/III degrees are 15, 10, and 14.  This is
diagnostic only: the projective charge-transport soundness lemma and full
q11/q13 corpus gate remain open.  Report:
`../2026-08-30-c80-ancestral-secant-hall-probe.md`.

## Former uniform strategy

The positive-overload and rematching questions below apply to restricted
continuations. The regular pentad precludes universal entry.

The November 28 continuation refutes injective unchanged winning-response
inheritance: a certified q = 13 exchange has two new defects sharing only one
eligible old label. A response-changing rule within the same ancestral
carrier pencil repairs all three retained matchings, with explicit winning
endpoint guards. Those three successors have zero overload. The later
q = 23 tests are in `../C80/report--live-transport.org` and
`../C80/report--conic-entry.org`.

Define a projectively natural bipartite incidence relation between

```text
consumed ancestral labels ↔ genuinely new defect fibres
```

across a complete opponent/reply exchange.

Prove a Hall-type rematching with:

1. every new defect assigned a distinct consumed ancestral label;
2. strict total support descent;
3. an update described by bounded projective incidence data, not an
   explicit growing matching or strategy table;
4. hereditary compatibility with strict `Ω` descent and the `B_cc`
   boundary.

If this fails, extract the first support-deficit set with its exact
field, state, exchange, neighbourhood, and independent replay.

After the rematching theorem, prove opponent-complete entry into the
globally charged survivor for at least one legal sixth at every five-point arc. Only then
does C82 receive a sound geometric reply family to count.

## Acceptance gate

Before the counterexample, this strategy had three possible milestones.

- a field-uniform Hall/rematching theorem plus strict-support descent;
- an explicit support-deficit counterexample;
- a sound replacement proof object of comparable strength that is
  projectively natural, growing-depth, nonrecursive in game value,
  and opponent-complete.

Finite selector purity, another q23 orbit sweep, a scalar potential,
or a fixed-depth shell does not pass.

## Key structural facts

- `PG(n,2)` is P for all projective dimensions `n≥1`.
- `PG(2m-1,q)` is P for odd `q` by a fixed-point-free elliptic
  projective involution.
- `PG(2,q)` is P for even `q`.
- `PG(4,3)` is computed P.
- Odd planes are Lean-proved for `q=5,7,11,13`; `q=3,9,17,19` are
  computed P. The q23 on-conic layer is rules-certified across all
  22 full-`PGL(2,23)` buckets; q25 has an all-P on-conic census.
- Odd-plane root P is equivalent to the residual size-three escape
  condition. Every size-three residual has `q²-9q+21` legal
  size-four extensions and `q-4` legal on-conic extensions.
- An off-conic intruder induces an involution on the conic. After
  intrusions, the conic residual is Node--Kayles on a union of
  involution matchings, coupled to off-conic capacity-two blocks.
- The exact residual exchange transform retains live vertices,
  load-one pair-conflict blocks, and load-zero active capacity-two
  blocks. It commutes with geometric play.
- `capOK` cannot be reached at fixed selected size uniformly:
  an `s`-cap with `capOK` forces `q≤binom(s,2)`.
- `Ω=0` is exactly `capOK`, but `capOK` alone does not imply P.
  `B_cc` supplies a direct persistent/adaptive copycat P boundary.
- The conditional causal-label theorem remains correct:
  `|U_A(h)|≤1` implies one-label injectivity. The q11 witness shows
  that this hypothesis is not uniform.

## Trust and scope

The universal odd-plane claim has a finite counterexample. The positive
results below retain their stated scopes.

| order/family | current trust |
| --- | --- |
| even `q`, `PG(2,q)` | Lean theorem |
| odd `q`, odd projective dimension | Lean theorem |
| `q=5,7,11,13` planes | Lean theorem |
| `q=3,9,17,19` planes | computed P |
| q23 on-conic escape layer | complete bucket census plus rules-only DAG check |
| q25 on-conic escape layer | complete all-P bucket census |
| q = 29 plane | second-player win, independently replayed finite strategy |
| q = 31 plane | first-player win, independently replayed finite strategy |
| all odd planes are P | false by q = 31 |

## Current files

- Canonical C80 truth ledger:
  `../2026-07-25-c80-status-ledger.md`
- Latest falsifier, replay script, and certificate:
  `../2026-07-29-c80-causal-one-to-many.md`,
  `../../rust/scripts/c80_causal_one_to_many.py`,
  `../2026-07-29-c80-causal-one-to-many.json`
- Ergodis transfer memo for the Hall-rematching theorem and exact
  support-deficit engine:
  `../2026-08-29-c80-ergodis-transfer-memo.md`
- Search/lookup companion with the full prior handoff, historical
  attacks, and report pointers:
  `2026-07-29-projective-cap-c80-lookup.md`
- Older chronological archive:
  `done/2026-07-08-projective-cap-game-handoff-archive.md`
- Incidental discovery track:
  `../2026-07-23-cap-discovery-track.md`
- Main solver:
  `../2026-07-06-grid-cap-solver.rs`
- S4 archive/query manual:
  `../2026-07-08-s4-memo-dump-query-manual.md`

## Active queue

1. **C1301.** Determine which of the 540 symmetry-breaking winning
   sevenths at 31 attain move 17. Both exceptional orbits do.
2. **C1296.** Verify the order-31 counterexample in Lean, starting with the
   frame-to-empty implication and the strategy checker.
3. **C82 / C520.** The original prerequisite was a sound geometric reply
   family. The q = 31 result supplies no uniform family to count.
4. C74 and C81 concern restricted constructions. C13 and C30 concern
   finite proof and certificate work at other orders.

The opening values at other orders and the least odd counterexample are
separate questions.

go C1301 cap classify which winning sevenths at 31 can force move 17
