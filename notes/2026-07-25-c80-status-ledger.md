# C80 canonical status ledger

**Lane:** `cap`. **Task:** C80. **As of:** 2026-11-29.

This is the single current truth ledger for C80. The projective-cap handoff
remains the program-level routing map; individual reports remain the evidence
and reproduction record. When prose elsewhere is shorter or older, use this
ledger's status labels and then consult the linked report.

The labels are strict:

- **PROVED:** field-uniform mathematical argument, with Lean status stated
  separately where applicable.
- **FINITE-CERTIFIED:** exhaustive on the named frozen domains only.
- **SETTLED NEGATIVE:** a proposed statement has a proof or an explicit
  certified counterexample.
- **OPEN:** not proved and not disproved.
- **SUPERSEDED:** useful historical route whose proposed conclusion is no
  longer live.

The cross-project
[`2026-07-26 results summary snapshot`](2026-07-26-results-summary-snapshot.md)
is an input bank, not C80 status authority.

## Universal odd-plane conjecture settled negatively

The empty plane PG(2,31) is **FINITE-CERTIFIED N**. The universal P claim
is **SETTLED NEGATIVE**. The first four moves form a projective frame.
Twelve of its 812 possible fifths complete the same regular pentad up to
projectivity. All 703 sixths there have a winning seventh, through 23
seven-point targets. The compact strategy and independent terminal replay
are in [the counterexample report](C80/report--unrestricted-counterexample.org).

For an arc carried into a larger field the exact new move count is known.
Transport by a fixed number of seven-point projective classes cannot
cover unbounded orders. [Uniform statements and proofs](C80/report--field-invariants.org).

The earlier [on-conic result](C80/report--on-conic-counterexample.org)
settled a restriction of the same opening. The remaining results below
retain their stated finite or conditional scope.

## What works

The November 28 local transport audit is recorded in
`notes/C80/report--edge-transport.org`. On a certified q = 13 exchange, an
ancestral-secant edge has no reusable old winning response: all three common
legal replies leave the old player an immediate terminal win. Thus unchanged
winning-response reuse is **SETTLED NEGATIVE** as a property of every such
edge. A restricted five-edge graph with explicit winning continuations still
matches both new defects to distinct consumed labels on that one exchange
(**FINITE-CERTIFIED**). This does not establish a uniform transport law or
opponent-complete entry. Complete-exchange accounting must include defects
born on the opponent half-move that persist through the reply; their count is
zero in the retained exchange, not proved zero uniformly.

The continuation in `notes/C80/report--incidence-packet.org` strengthens the
negative: an admitted q = 13 exchange has two new defects whose complete
unchanged winning-response inheritance graph has only one old label in its
neighborhood. This is **SETTLED NEGATIVE** for injective unchanged inheritance
on ancestral secants. Moving old and new responses along another line through
the same ancestral carrier gives an incidence rule with explicit winning
endpoint guards; it matches all births on three retained exchanges
(**FINITE-CERTIFIED**). All three successors have zero overload. Coverage on
positive-overload successors, hereditary support updates, and uniform
opponent-complete entry remain **OPEN**.

The three retained q = 23 replacement types give the first positive-overload
successor tests of this rule. The fixed quartet guard is **SETTLED NEGATIVE**
on all three marked exchanges. Allowing a terminal-pair new endpoint retains
the same carrier condition and covers the sole birth in each exchange
(**FINITE-CERTIFIED**). These are two distinct successor positions. Every
winning defect reply exhausts overload, so positive-overload continuation
after these newly born defects and multi-birth Hall coverage above the
boundary remain **OPEN**. See `notes/C80/report--live-transport.org`.

The autumn strategy review, `notes/C80/report--conic-entry.org`, separates
opening coverage from forced continuation inside a chosen position. At q = 11
some openings have winning on-conic replies only with zero concurrent chord
matchings. At q = 17 every winning on-conic reply has at least two. A
field-independent set of allowed concurrency counts that is both sound and
opening-complete is **SETTLED NEGATIVE**. In the q = 23 rank-zero obstruction,
the inherited defect (14,3) has one winning reply among 17, leaving positive
overload (**FINITE-CERTIFIED**). Each of the next nine opponent moves admits
a geometric response ending play or leaving exactly two further moves.

Strict deletion covers every opponent after both q = 11 forced-opening
choices and the unique q = 17 choice (**FINITE-CERTIFIED**). Both q = 11
roots admit direct answers. At q = 17 the exact minimum is one deletion for
12 opponents and two for 88. For any odd field, the linear conic-projectivity
stabilizer of six selected points, their distinguished sixth point and a
legal opponent has order one or five (**PROVED**, mathematical argument).
Order five forces one eight-point reply target up to projectivity at each
eligible field. It is terminal at q = 11. See `notes/C80/report--opening-deletion.org`.

The exceptional eight-point position at q = 31 is N (**FINITE-CERTIFIED**).
Exactly 160 of its 320 legal moves win for the mover. On the other 160 the
responder has a strict-deletion strategy. Independent rules replay covers
all 32 dihedral orbits. Hence the unique equivariant answer to either fixed
opponent at the marked six loses. See `notes/C80/report--pentad-q31.org`.

Both fixed opponents also defeat every asymmetric reply (**FINITE-CERTIFIED**).
The exceptional six is N. All three order-five-fixed sixths at the underlying
pentad give the next player a win. This supplies the fixed cases used in
the on-conic counterexample above.
See `notes/C80/report--fixed-q31.org`.

| result | status | exact scope |
| --- | --- | --- |
| `Y_NK` boundary law | **PROVED** | Under `capOK`, the residual game is Node--Kayles on the full legal conflict graph, so P is equivalent to Grundy zero. The mathematical proof is reviewed; no claim here of a completed Lean formalization. [Proof](2026-07-23-c523-ynk-guard-proof.md) |
| Secant size barrier | **PROVED** | An `s`-cap with `capOK` forces `q <= binom(s,2)`; hence no fixed-size route to `capOK` can be uniform. [Report](2026-07-24-c80-capok-depth-obstruction.md) |
| Absorption clock | **PROVED** | Total capacity-two overload `Omega` is the exact well-founded absorption coordinate; the simpler secant-barrier split is not sufficient. [Report](2026-07-24-c80-secbarrier-survival-absorption.md) |
| Strict-overload kernel `K_Omega` | **PROVED definition/induction; FINITE-CERTIFIED entry gates** | The maximal value-independent survivor defined from `Y_NK` is P by well-founded induction. Exact q5/q7/q13/q17 gates pass. [Report](2026-07-24-c80-strict-overload-kernel.md) |
| Exact residual exchange transform | **PROVED** | The depth-free transform absorbs historical pencils into pair-conflict and active capacity-two blocks and is an exact game-tree morphism. It is not yet a useful finite-dimensional quotient. [Report](2026-07-25-c80-residual-exchange-morphism.md) |
| Adaptive copycat boundary `B_cc` | **PROVED as a structural sufficient boundary; FINITE-CERTIFIED reach** | Replaces the finite Grundy oracle on the visited q13/q17 leaves; the first q19 boundary probe is positive. This does not prove uniform reach from escape roots. [Report](2026-07-25-c80-adaptive-copycat-survivor.md) |
| q17 frozen descent | **FINITE-CERTIFIED** | The q17 three-intruder domain closes by depth-two routing into `Y_NK`; q13/q17/q19 data do not prove uniform bounded depth. [Report](2026-07-23-c524-capover-core-depth2.md) |
| Marked q17 defect thread | **FINITE-CERTIFIED** | Four bad fibres form one Klein-four orbit with common Gallai--Edmonds type and an adaptive `4 -> 2 -> 0` repair thread. [Report](2026-07-25-c80-tutte-defect-contraction.md) |
| Tangent-plus-triple coverage identity | **PROVED; FINITE-CERTIFIED value census** | `kappa_T(x,y)=|Legal(T+x+y)|` has an exact pair-conflict plus collinear-triple formula. Minimum-`kappa` replies are value-unsound at q17/q19. [Report](2026-07-25-c80-tangent-triple-coverage-datum.md) |
| Uncovered-locus boundary rewrite | **FINITE-CERTIFIED; SUPERSEDED packaging** | The q17 small loci are classified exactly. Rank-zero `B_cc`, plus one direct exchange for four q19 fibres, gives an opponent-complete value-pure correspondence: `49/49 P` at q17 and `67/67 P` at q19. Its explicit witnesses are superseded by `R_small` below. [Report](2026-07-25-c80-uncovered-locus-boundary-rewrite.md) |
| Bounded small-shell correspondence `R_small` | **PROVED soundness; SETTLED NEGATIVE uniformly** | The fixed incidence formula eliminates explicit `B_cc` pairings and gives `49/49 P` q17 and `69/69 P` q19 selected edges. The first q23 P control has `0/118` coverage, and all 181 replies to root opponent `(0,0)` miss the survivor. [Positive finite gate](2026-07-25-c80-q19-rank-one-incidence-shell.md), [q23 falsifier](2026-07-25-c80-q23-small-shell-falsifier.md) |
| q23 defect-three update | **PROVED sound for one target; FINITE-CERTIFIED** | The unique minimum-defect follower has a three-point noncollinear mutually legal defect locus. Every defect move has two replies sending rank `3 -> 0`; with direct boundary replies elsewhere this gives `24/24` coverage and 50 sound edges. [Report](2026-07-25-c80-q23-defect-three-update.md) |
| q23 recursive defect-rank survivor | **PROVED soundness; FINITE-CERTIFIED reach** | The well-founded `F_d` survivor uses `d=|Def|`, the `B_small` boundary, and strict defect-rank replies. All 118 outer fibres of the normalized q23 control enter `F_d`; 24,568 ranked states and 25,479 defect obligations are checked without minimax or the C54 value label. [Report](2026-07-25-c80-q23-defect-rank-descent.md) |
| q23 rank-zero correspondence `R0` | **PROVED soundness; FINITE-CERTIFIED exact compression on ten controls; FIRST FAILURE FOUND** | `R0(T;o,p)` requires every defect of `T+o+p` to have a reply to defect rank zero. It equals `F_d` exactly on the first ten canonical controls: 1,163/1,163 fibres, 12,496 common edges, and 77,632 candidates. The eleventh control `(6,5)` has the first `F_d\R0` edge, `(12,20)->(16,15)`, at rank 30 and `Omega=72`. Its sole direct failure is defect move `(14,3)`; recursive reply `(18,21)` drops to a rank-one, `Omega=1` `R0` state. Thus `R0` remains the base packet but is not the full recursive survivor even at q23. [First four controls](2026-07-25-c80-q23-fourth-control-rank-zero.md), [canonical sweep and first failure](2026-07-25-c80-q23-canonical-rank-zero-sweep.md) |
| Obligation-deletion survivor `F_del` | **PROVED soundness; SETTLED NEGATIVE as an exact `F_d` compression** | Require `Def(S+x+y)⊊Def(S)` at every defect response. Finite-set induction proves the hereditary survivor P. It equals `F_d` on the first rank-30 target and every outer target of the next nine canonical controls, but fails first at control index 20: the unique `F_d` response to one obligation sends rank `27→2`, removes 26 old defects, retains one, and creates one replacement. The successor is already in `F_del`, so literal inclusion—not descendant complexity—is exactly the obstruction. [Positive target](2026-07-26-c80-q23-obligation-deletion-rewrite.md), [first failure](2026-07-26-c80-q23-obligation-deletion-sweep.md) |
| Replacement lineage and ancestral charge | **FINITE-CERTIFIED charge; SUPERSEDED mechanism interpretation** | The replacement is created by the opponent half-move and transporting its old label makes support drop `27→2`; together with 26 ordinary deletion fibres this still covers the marked root, whose successor is in `F_del`. The former endpoint-degradation interpretation is false: the causal move also kills the purportedly surviving certificate reply, so the displayed mask containing that reply is invalid. The projective endpoint-transport incidences remain true as counterfactual geometry, not as a surviving `B_small` certificate. The next exact edge is projectively equivalent and inherits the same correction. Uniform injective ancestry remains open. [Original edge](2026-07-26-c80-q23-replacement-lineage.md), [semantic audit](2026-07-28-c80-two-mechanism-falsifier.md) |
| First projectively new replacement type | **PROVED sound for a second marked projective type; FINITE-CERTIFIED** | The first replacement outside the prior 12,144-element marked orbit is created by the reply half-move. Its unique former `B_small` certificate loses the certificate reply itself on the secant through opponent and reply, while both boundary endpoints survive. The new defect inherits the causal reply's old label, support drops `34→1`, and 33 deletion fibres plus this lineage fibre cover the root. Selecting one old endpoint leaves a three-move terminal-response star, giving a direct P shell. Causal-half-move ancestry survives without branching or collision. Under the corrected taxonomy this is pure certificate-reply deletion, while Type I is reply deletion plus an endpoint side effect. Independent determinant replay agrees. [Report](2026-07-26-c80-q23-first-new-replacement-orbit.md) |
| Next marked replacement orbit | **PROVED sound for a third marked projective orbit; FINITE-CERTIFIED** | After quotienting the first two 12,144-element marked orbits, the next new orbit occurs only at canonical control 88. It is reply-created certificate-reply deletion: support drops `23→1`, with no branching, collision, or unlabelled creator, and 22 deletion fibres plus one lineage fibre close the root. The selected secant pivot may be an earlier outer-exchange point rather than the current opponent. Under the corrected taxonomy this is the same reply-deletion class as the other two orbits, with both endpoints surviving here. A Rust line-load backend and independent Python determinant replay check the witness and terminal shell. [Report](2026-07-26-c80-q23-next-marked-replacement-orbit.md) |
| Three-orbit q23 replacement exhaustion | **FINITE-CERTIFIED COMPLETE on the canonical q23 P-control corpus; mechanism prose corrected** | After quotienting all three pairwise-disjoint 12,144-element marked orbits, the sweep exhausts the remaining 75 controls (indices 88--162), 8,703 opponent fibres, and 579,404 outer reply candidates. All ten necessary replacement witnesses lie in the known union (Type II: 4; Type III: 6), with independent Python witness and determinant replay. Hence no fourth orbit, branching, collision, or unlabelled creator occurs later in this q23 corpus. The former “no third mechanism” conclusion is withdrawn because Type I already has simultaneous reply and endpoint deletion. This is finite q23 closure, not a uniform odd-q ancestry theorem. [Census](2026-07-28-c80-q23-after-three-replacement-orbits.md), [correction](2026-07-28-c80-two-mechanism-falsifier.md) |
| Two-mechanism causal classification | **SETTLED NEGATIVE; corrected local lemma PROVED** | The original Type-I representative does not preserve its unique `B_small` certificate reply: the causal opponent kills that reply and one boundary endpoint on two selected secants. Hence the reported exclusive endpoint-degradation/certificate-reply-deletion taxonomy is false already at q23. Uniformly, a former certificate can fail because its reply is deleted, possibly with endpoint side effects, or—if the reply survives—because the causal move literally consumes one of the two boundary endpoints. Types I--III all realize reply deletion. The finite one-to-one ancestral charge remains valid, but injectivity does not follow from certificate uniqueness. [Report](2026-07-28-c80-two-mechanism-falsifier.md) |
| Causal certificate-exchange nonpacking | **PROVED conditional injectivity; SETTLED NEGATIVE uniformly** | If at most one fully attacked old `B_small` certificate fibre remains uncompensated, the new-defect set has size at most one and the single causal-label update is injective. The hypothesis is not uniform: at q11 one old-labelled causal reply creates two uncompensated fibres. The move is itself a shared old certificate reply for both, so selecting it consumes both certificate copies; this also corrects the former secant-carrier alternatives. The q23 carrier counts `3,7,7 -> 2,6,6 -> 1,1,1` and the exhaustive q3/q5/q7 negatives remain valid finite evidence only. [Conditional theorem and finite carrier](2026-07-29-c80-causal-nonpacking.md), [q11 falsifier](2026-07-29-c80-causal-one-to-many.md) |
| First uncompensated one-to-many replacement | **SETTLED NEGATIVE for the local causal-label crown; EXPLICIT q11 COUNTEREXAMPLE** | For `A={(1,3),(5,2),(9,6),(10,1)}`, opponent `(4,4)`, and causal reply `(7,10)` over `F_11`, both played moves are distinct members of `Def(A)`, `Def(A+o)=empty`, and `Def(A+o+h)={(0,5),(6,5)}`. Both new fibres are uncompensated. Primary bitmask and independent affine-determinant replay agree. Seven old labels versus two new defects leaves global cardinality surplus, so a Hall/rematching survivor remains open even though one-label causal transport is false. [Report and certificate](2026-07-29-c80-causal-one-to-many.md) |

These results provide a sound boundary, a well-founded rank, and an exact
continuation object. They do **not** yet provide the uniform
`for every opponent, choose a sound lower-rank reply` theorem pursued in the earlier continuation strategy.

## What has been proved to fail

| route or claim | status | decisive obstruction |
| --- | --- | --- |
| Uniform fixed-depth routing into `capOK`/`Y_NK` | **SETTLED NEGATIVE** | The secant size barrier forces growing selected-set size. |
| Secant barrier alone implies survival/P | **SETTLED NEGATIVE** | It is necessary, not sufficient; post-barrier `capOK` need not be P. |
| `Y_NK0` as complete descent boundary | **SETTLED NEGATIVE** | It misses the full-graph guard and leaves certified N gaps. [C522](2026-07-23-c522-ynk0-descent-completeness.md) |
| Bounded gadget or conic-type Grundy law | **SETTLED NEGATIVE** | Gadget count/size grow and the conic-type census is value-mixed. [C528](2026-07-23-c528-overload-profile.md) |
| Fixed finite exact residual signature | **SETTLED NEGATIVE** | Sealed conic subsets already give an unbounded number of P-valued `Y_NK` heights. [Report](2026-07-25-c80-finite-signature-no-go.md) |
| Arbitrary fixed-dimensional unbounded-range coding as a crown | **SETTLED VACUOUS** | A natural number can encode the whole residual, so existence without an information/update restriction proves nothing. [Report](2026-07-25-c80-unbounded-coordinate-congruence.md) |
| Pure-extension/even-faceted ranked survivor | **SETTLED NEGATIVE** | False at every q13/q17 escape root. [Report](2026-07-25-c80-pure-extension-survivor.md) |
| Persistent normalized marked-secant class | **SETTLED NEGATIVE** | Fails at the first q17 persistence gate. [Report](2026-07-25-c80-marked-secant-profile-persistence.md) |
| Forgetful cross-depth retraction | **SETTLED NEGATIVE** | Every tested positive lower-kernel reply creates new marked-pencil data that cannot be forgotten. [Report](2026-07-25-c80-exchange-retraction-falsifier.md) |
| Clean positive matching lift at every rank | **SETTLED NEGATIVE** | Four q17 fibres have Tutte deficiency two; adaptive exchange repairs only the finite thread. [Report](2026-07-25-c80-positive-pairing-shell.md) |
| Coupled overload-retention/Tutte-excess scalar bank | **SETTLED NEGATIVE** | Raw strict-reply graphs have zero excess and q17 decoys retain more overload than repairs. [Report](2026-07-25-c80-coupled-overload-tutte-bank.md) |
| Feature thresholds / marked-secant profile selector | **SETTLED NEGATIVE as tested class** | Repairs separate diagnostically from spoilers, but low-dimensional thresholds are impure or interpolate the finite sample. [Report](2026-07-25-c80-marked-secant-spoiler-repair-compare.md) |
| Sparse-complement minimum-degree closure | **SETTLED REDUNDANT** | The proposed survivor equals `F_cc`; its positivity condition already implies the measured lower bound. [Report](2026-07-25-c80-sparse-complement-node-kayles-lemma.md) |
| Live-secant equivariant correspondence | **SETTLED NEGATIVE** | q17 fibres are `1 P + 22 N`; q19 is `39 P + 8 N`. Equivariance does not give soundness. [Report](2026-07-25-c80-equivariant-live-secant-correspondence.md) |
| Central-involution and history-torus rewrites | **SETTLED NEGATIVE** | q17 has no usable central replies; the enlarged torus relation is incomplete and value-impure. [Central](2026-07-25-c80-central-involution-rank-datum.md), [history](2026-07-25-c80-history-torus-obligation-rewrite.md) |
| Clebsch conic-matching quotient bridge | **SETTLED NEGATIVE** | Legal moves induce no matching on selected marks; live marks have negligible coverage; the full-conic degree grows with q. [Report](2026-07-25-c80-continuation-conic-matching-bridge.md) |
| Greedy minimum continuation deficiency | **SETTLED NEGATIVE** | Exact `kappa` minimizers are mostly N on the q17 isolates and q19 control. [Report](2026-07-25-c80-tangent-triple-coverage-datum.md) |
| Uniform bounded small-shell coverage | **SETTLED NEGATIVE** | On the q23 P target `S4(1,2,3,4)+(0,0)+(5,2)`, no opponent has an `R_small` reply (`0/118`); no alternative root reply after `(0,0)` enters the survivor (`0/181`). [Report](2026-07-25-c80-q23-small-shell-falsifier.md) |
| Greedy recursive minimum-defect choice | **SETTLED NEGATIVE on the q23 control** | Only 27/118 outer fibres have a recursively sound minimum-rank reply. The first greedy branch reaches a rank-one state whose unique defect opponent has three replies and minimum successor rank one; a nonminimum outer reply restores descent. [Report](2026-07-25-c80-q23-defect-rank-descent.md) |
| Defect-rank/degree extremal selectors | **SETTLED NEGATIVE on the q23 control** | Maximizing rank, descent degree, total descent edges, rank-drop margin, or defect-deletion updates covers only 31--62 of 118 fibres. The full bounded incidence relation `R0`, not a scalar extremum, is required. [Report](2026-07-25-c80-q23-rank-zero-correspondence.md) |
| Strict obligation deletion as the full defect-rank proof object | **SETTLED NEGATIVE on the canonical q23 sweep** | After nine complete later controls and 11,075 common `F_d/F_del` edges, control index 20 contains the first `F_d\F_del` target. Its blocking obligation has a unique `F_d` reply, and that reply necessarily creates one new defect while dropping rank `27→2`. [Report](2026-07-26-c80-q23-obligation-deletion-sweep.md) |

These negatives rule out the named statements and natural domains. They do
not prove that every bounded-formula proof object or every value-only factor
is impossible.

## Tried, informative, but still unresolved

| object/question | current evidence | missing theorem |
| --- | --- | --- |
| Scale-aware survivor `F_alpha` | **FINITE-CERTIFIED:** `F_1/4` contains tested q11/q13/q17 roots; q19 passes through `alpha=3/4` and fails at `9/10`. | A q-independent positive retention bound, or a proof that none exists. [Reports](2026-07-24-c80-scale-survivor-falsifiers.md), [marked retention](2026-07-25-c80-marked-secant-retention.md) |
| `B_cc` reach from escape roots | Boundary itself is sound and finite probes pass. | Uniform growing-depth routing into `B_cc`. |
| Ranked survivor `F_q` | Required interface is clear: direct, nonrecursive, strict-`Omega`, and P-sound. | An opponent-complete reply theorem independent of lower-survivor/minimax queries. |
| Equivariant bounded-formula reply correspondence | `R_small` is projective, fixed-arity, and sound, but q23 disproves coverage. | A growing-rank update, not another fixed shell. |
| Global ancestral-label rematching survivor | The q23 corpus has finite one-to-one causal drops, but q11 disproves per-causal-move exchange nonpacking: one labelled reply creates two uncompensated defects. In that witness seven old labels disappear while only two new defects arise, so global cardinality surplus survives the local branching. | Define a projectively natural consumed-label/new-defect incidence relation and prove a Hall-type rematching with strict support descent, or extract the first support-deficit set. Then prove opponent-complete entry without an explicit growing label table. |
| C82 abundance | No counting problem is released yet. | First obtain C80's sound opponent-complete geometric fibres; only then count projected replies. |

## Earlier continuation question

The order-31 calculation closes the universal opening question. Hall
rematching can still describe restricted continuations, but a strategy
from the regular pentad would need a losing sixth to enter. None exists.

The former live C80 statement,

```text
Prove projectively and uniformly that all but at most one fully attacked
B_small certificate fibre acquires a replacement certificate, and prove
the separate strict ancestral-support deletion surplus; or extract the
first uncompensated one-to-many replacement.
```

is settled negatively by the q11 witness
`A={(1,3),(5,2),(9,6),(10,1)}`, `o=(4,4)`, `h=(7,10)`.
Here `Def(A+o)=empty` but `Def(A+o+h)={(0,5),(6,5)}`. The causal
move is itself a shared old certificate reply for both fibres, so
the previous secant-carrier alternatives were incomplete and a single
causal label necessarily branches. The resulting restricted continuation question was:

```text
Define the global consumed-ancestral-label/new-defect incidence relation.
Prove a projectively natural Hall rematching with strict support descent,
or extract the first support-deficit set. Then prove opponent-complete
entry into the globally rematched charged survivor.
```

Do not promote a finite q17 selector, a value/minimax lookup, an explicit
`Theta(q)` exception list, an arbitrary encoding of the whole residual, or
another scalar threshold fit. None meets the proof-object interface.

## Maintenance rule

Update this file whenever a C80 experiment changes a label, closes an open
row, or introduces a genuinely new live route. Detailed reports should link
back here; the program handoff should carry only a concise delta and a link.

go C1296 cap verify the order-31 counterexample in Lean
