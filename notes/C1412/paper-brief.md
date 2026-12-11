# Paper brief: conference-noise-metastability

Standing author decisions for `papers/conference-noise-metastability`. Every revision round, worker
and referee triage reads this first; a decision here changes only with Tavis's word.

## Read this first: who the paper is for

**The paper is written for Steven Strogatz.** Its primary reader is Strogatz and the
rigorous-synchronization mathematicians around him (Kuramoto landscapes, global synchronization on
dense and random graphs). It was written to draw him in. Every reviewer, referee persona and worker
judges the front matter (title, abstract, introduction, Main Theorem, key idea) and every main-text
section opening as that reader would: does a Kuramoto mathematician see the phenomenon, the theorem
and why it is true, in his language, without wading through metastability machinery?

- A cold or referee reader is **not** asked to review as a metastability probabilist (Bovier, Landim
  personas) unless the brief for that read says so explicitly. Probabilists are the *verifiers*: they
  check the appendices, and their demands do not move into the main text.
- A request that adds machinery, generality or method literature to the main text is a defect of the
  request, not of the paper, unless it fixes a gap in a proof. Report it as "belongs in an appendix".
- The voice reference for the primary reader is `notes/C1412/strogatz-voice.md` (how his own best
  papers are written), together with the v0.2.0 release text.
- **Appeal to him, do not ape him** (Tavis, 2026-12-10). Borrow his principles: phenomenon
  first, a named expectation that fails, a picture, numbers instead of adjectives, a plain line
  between what is proved and what is believed. Do not borrow his signature phrases ("razor's edge",
  "trusting intuition here can be dangerous", "mysteries abound", "much remains to be learned"),
  his openings with a myth or an anecdote, or his words of feeling ("sadly", "remarkably"). Where his
  habits conflict with `papers/style-guide.md`, the style guide wins: the precise Main Theorem stays
  in the introduction, and the paper does not call its own results surprising.

## Decisions

- **Acknowledgment** (Tavis, 2026-12-10, revised the same day). The Strogatz acknowledgment keeps
  its first sentence with its public link; the second sentence ("The mathematical question answered
  here was not among the questions posed at the outset.") is removed. The same sentence is removed
  from the README acknowledgment (Tavis, 2026-12-10); its other sentences stand.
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
