# Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_fano_heights.pdf) · [Verification and replay](verification/README.md) · [Claim and proof ledger](claim-proof-novelty-ledger.md) · [Literature audit](literature-audit.md)

Two Fano surfaces give cycles on the fifth power of 176c2. In the specified rational normalization the finite contribution to their height matrix is zero except for the second diagonal entry, where it equals \((496/45)\log 11\). The note identifies the remaining complex integrals, gives a second formula on the source Jacobians, and proves a mixed-height normalization at a smooth CM fibre. The real regulator at 176c2 remains open.

Run `make check` here to build the manuscript and check the portable arithmetic certificates (Python 3.11+, GNU Make and Nix; a preinstalled TeX environment with XeLaTeX, BibTeX and latexmk can instead use `make check TEXSHELL=`). The full geometric generators and their original execution environments are indexed in the verification guide.

At release, the standalone repository **sym5-fano-heights** will be the public home of the paper and its `verification/` supplement. The geometric inputs and replay generators are pinned at source revision `30ecfdff0`. The in-tree commands, run from the paper directory, include `python3 verification/check.py` for the portable checks and `python3 verification/crossing-example.py` for the worked wall intersection. The [replay guide](verification/README.md) gives the native marked-plane, full wall and theta replays.

The [computational referee packet](verification/referee/README.md) includes the versioned archive, its SHA-256 digest, a pinned public dependency and a claim-to-file map.
