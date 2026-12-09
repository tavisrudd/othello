# C1415: conference-noise-metastability delta (2026-12-09)

Scope: the parts of C1415 that touch `conference-noise-metastability` (first TODO, and the
MSK P0 item of the second). Done from the C1412 session, which owns the paper's edits.

## 1. `conference-noise-revision-packet (1).zip`: no delta

Every file of the packet is byte-identical to `notes/C1407/intake/` (`cmp` per file; the
packet's `SHA256SUMS` hashes to the same value, 47e58409…c55d7, as C1407's). C1407 (DONE)
triaged and integrated that packet: Moessner–Chalker threshold, Holmes-Cerfon and Hsu
antecedents, Post–Simmer comparison (`notes/C1407/post-simmer-comparison.md`), T1–T7 polish
(`notes/C1407/technical-triage.md`). Live `body.tex` cites Moessner, Holmes-Cerfon, Hsu, Post
and Simmer. Nothing to reapply; the duplicate was not restaged.

## 2. Marvel–Strogatz–Kleinberg (2009) P0: already satisfied

C1407 commit 3582e1574 added `\bibitem{marvel}` and the related-work sentence (body.tex,
"Related work" paragraph): the Paley signings on six and ten nodes are zero-energy jammed
states of the MSK triad energy, and the balanced-triangle equality is equivalent to
C² = (n−1)I for signed complete graphs.

The Strogatz packet's paragraph adds one point the live text leaves implicit: in MSK the edge
signs are the variables and the energy sums triangle sign products, while here the signing
is fixed and the phases move. Applied in C1412 as one sentence (see C1412 report for the
commit). The packet's disclaimer clause ("not the discovery of the Paley signings…") is not
taken: the paper makes no such claim, and the style guide asks for one neutral priority
statement.

## 3. Deferred (not this paper's release)

- Packet P1 "optional outlook" on order-26 Paley ground states (GKZ20, 130 regular
  descendants): owned by C1403/C1404/C1414; GKZ20 unverified here.
- P1 cross-paper remarks (`clebsch-passages`, `chordal-conference-reconstruction`,
  `conference-cut-spectra`, `m0n-forgetful-rigidity`), the thermal inverse-inference
  note, the structural-balance linearization note and the packet scripts remain open on
  C1415's second TODO.

Packet staged at `notes/C1415/intake/` (hashes verified against its `SHA256SUMS`).
