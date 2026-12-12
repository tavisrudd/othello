You are a fresh research advisor for card C1447 in /home/tavis/src/othello. Read AGENTS.md first.
Do NOT edit, create, stage or commit files, and do not change card state. Your final message is
your whole deliverable.

Read, in this order:
- notes/C1447/index.org (card)
- notes/C1447/2026-12-12-c1447-formcarry-report.md (current state: form-carry complex for W(5,q),
  H^1 = 2 at q=2 from Sp6(Z/4) and parabolic-quadric Q(6,Z/4) models, H^1 = 1 at q=3, plane-local
  variant H^1 = 64 at q=2, odd-q proof route, mystery ledger)
- notes/C1447/2026-12-12-c1447-review-codex-astra.md (earlier review)
- only as needed: notes/C1447/2026-12-12-c1447-stage2-report.md, the C1444 report sections on
  Theorem C, Lemma P and the section 6.7/6.11 bridge (notes/C1444/), and notes/C1447/code/*.py.

Question: what are we missing about the REACH and CEILING of this research line, and what extra
value ("juice") is cheaply in reach now? Think like Terence Tao reviewing a promising but
narrowly-scoped programme: opportunities, hidden structure, better framings, defects, other methods.

Cover at least:
1. Ceiling: the strongest theorem this line could plausibly reach (all Moufang buildings of rank
   >= 3? all spherical buildings via Tits' classification? higher-order thickenings W_n, i.e.
   classification of Klingenberg/Hjelmslev buildings over all finite local rings? affine
   buildings' floors?). What is the right general statement, e.g. "first-order thickenings of the
   building of G(F_q) <-> lifts of the group scheme up to isogeny", and how would it relate to
   SGA3 deformation theory, H^2(G, Lie) and the special isogenies (B_n/C_n char 2, F4 char 2,
   G2 char 3)? What known theorems (Tits embedding, Hjelmslev/Klingenberg geometry, Hanssens–Van
   Maldeghem, Lück, cohomology of finite groups of Lie type) already cover parts of it?
2. Reach: which other families are cheap to test now with the existing code shape (Q(6,q) and
   Q+(7,q) / triality, Hermitian H(5,q^2), W(7,2) rank 4, PG vs polar at q=4 via a sparse
   solver), and which single computation would most sharpen or falsify the revised conjecture
   ("dim H^1 counts the W_2 / F_q[eps] models")?
3. Mysteries in the ledger: the word-zero class R at q=2, the plane-local excess (incidence image
   56 + 6), dim B values 294 and 1799. Propose concrete explanations and cheap tests.
4. Proof strategy: is there a slicker route than porting Lemma P (e.g. a spectral sequence over
   the building / Solomon–Tits, Curtis–Tits–Phan amalgam presentations, vanishing of H^1 of the
   apartment complex, Quillen-style arguments)? Which would give all q and all types at once?
5. Payoffs outside the card: consequences for group cohomology (dim H^2(G(q), adjoint) at small
   p), for codes or finite geometry, for other repository lanes; possible paper shape and whether
   it is a paper now or after which result.
6. Defects or risks in the current claims that a referee would hit first.

Output: Summary (5 bullets), then numbered sections matching 1–6, then a ranked list "Juice to
squeeze now" (each item: what, why it matters, estimated cost, cheap/expensive), then "Things to
queue later". Mark anything unverified as unverified; do not invent citations, give arXiv ids or
precise bibliographic data only when you are confident.
