# C1416 intake provenance

Externally produced Sym7 research material, imported unchanged for review. Nothing in this
directory is Othello-standard evidence; the rewritten certificates live under `notes/C1416/bundle/`.

| Source archive                                    | SHA-256                                                            |
|---------------------------------------------------|--------------------------------------------------------------------|
| `~/Downloads/sym7_tate_followup_packet.zip`       | `ef0818e1fb15fea5216e5732dadaa058460d277df42e6841d8b24ff025a49349` |
| nested `prior_audited_packet.zip`                 | `875b29029c172e070801e774aa64f30c5ae0f122dee48f17462a68cd50ac34b4` |
| `~/Downloads/sym7_research_packet.zip`            | `4beb4bbddb75075096f0d8eb90461339dda0f2be56240dcac0acaa75bc245195` |

Layout:

- `README.md`, `SHA256SUMS`, `followup/`: top level of the follow-up archive (third packet).
- `prior/`: the nested `prior_audited_packet.zip`, unpacked (the zip itself is not kept).
  `prior/original/` is the first packet; `prior/audit/` is the red-team addendum (second packet).
- `~/Downloads/sym7_research_packet.zip` was checked file-by-file and is byte-identical to
  `prior/original/` (CLAIMS.md, README.md, results.json, sym7.pdf, sym7.tex, verify.py), so it is
  not imported separately.

Both archive `SHA256SUMS` files verify against the unpacked files.

As-is replay (2026-12-09): `followup/replay.sh` (GCC from nixpkgs, Python 3 with SymPy from `uv`)
regenerated `traces11.csv`, `traces5.csv`, `redesign_traces5.csv`, `results11.json` and
`results_followup.json` byte-for-byte. This confirms only that the supplied programs reproduce
their supplied outputs; it is not an independent check.
