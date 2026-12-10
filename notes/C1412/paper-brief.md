# Paper brief: conference-noise-metastability

Standing author decisions for `papers/conference-noise-metastability`. Every revision round, worker
and referee triage reads this first; a decision here changes only with Tavis's word.

## Decisions

- **Acknowledgment stays** (Tavis, 2026-12-10). The Strogatz acknowledgment is kept as written,
  even when a referee or the style guide's "no process details" rule flags it.
- **Audience** (Tavis, 2026-12-10: "this was written to lure Steven in"; "far more likely to be read
  by mathematicians than physicists"):
  - *Primary reader:* Steven Strogatz and the rigorous-synchronization mathematicians around him
    (expander-graph global synchronization, Kuramoto landscape theorems). The front matter (title,
    abstract, introduction, main theorem, key idea) is written for this reader, in Kuramoto
    language, as v0.2.0 was.
  - *Verifiers:* probabilists working on metastability (capacities, resolvent/martingale routes).
    They are served by the body and the appendices: complete proofs and the method literature. Their
    demands do not move into the front matter.
  - *Adjacent:* physicists (order by disorder) and semiclassical analysts get a sentence or a remark,
    not structure.
- **Reference text: v0.2.0** (Tavis, 2026-12-10: "I feel we are drifting"). The spine and voice of
  the v0.2.0 release (mirror tag `v0.2.0`, `~/src/math-papers/conference-noise-metastability`) are
  the reference against which later growth is judged.
- **Core rule** (Tavis, 2026-12-10): keep the core tight and easy for the primary reader to read.
  Anything that distracts from the flow and is not essential to the proof and the story goes to an
  appendix or is dropped. A referee request enters the main text only if it fixes a gap or serves
  the spine.
- **Spine adopted** (Tavis, 2026-12-10): `spine-plan.md` revision 2 (merged after the two spine
  reviews). Off-spine seeds are parked in `notes/C1412/off-spine-holding.md`; no companion paper is
  started until one of them grows a new theorem.
- **Cold reads** (Tavis, 2026-12-10): every cold or referee reader of this paper is given this brief
  (target statement and audience) and `spine-plan.md` revision 2 (the spine), together with
  `papers/style-guide.md`, and judges the manuscript against them.
