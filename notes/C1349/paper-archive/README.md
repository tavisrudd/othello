# Second-fibre paper evidence archive

This archive preserves the tracked second-fibre verification bundles from
`papers/sym5-fano-heights/verification` at repository revision `69d1c5d2`.
The four source directories were clean when copied. The archived `sections/`
files are exact Git blobs from that revision, preserving the manuscript
statements and their source context alongside the detailed proofs. The files retain their
original bytes and their original checksum manifests. The adjacent shared
inputs are the exact files pinned in `family-heights/dependencies.json`.
The source paper's history remains available in Git.

From `notes/C1349/paper-archive`, the portable checks are:

```sh
bash verification/family-central/replay.sh
bash verification/family-transfer/replay.sh
bash verification/family-heights/replay.sh --check
nix develop "path:$(realpath ../../../papers/sym5-fano-heights)#family" -c bash verification/family-graphs/replay.sh check
sha256sum --strict -c SHA256SUMS
```

These checks passed after the copy. The graph check uses the paper’s pinned
`family` shell, including PARI/GP and Singular; it checks the retained
geometric and transport certificates but does not repeat line enumeration.
The top-level checksum covers the section sources, this index, every archived
bundle file and the pinned adjacent inputs; it excludes only itself. Each bundle's README documents the full
replays and their additional dependencies. Commands in those READMEs that
say to run from the paper root now run from this archive directory instead.
The height check validates the retained derivative and Green certificates;
it does not recompute the analytic integrations or derivative evaluator.

## Historical links in certified reports

Some original reports are checksum-pinned and retain links into the paper
that may no longer resolve in the working tree. Their exact paper sources
remain in Git at revision `3b38f41a9`: in particular,
`papers/sym5-fano-heights/sections/other-fibres.tex` contains the named-fibre
independence proposition and family Selmer proposition formerly numbered
9.1 and 9.3. Revision `69d1c5d2` contains the later shortened sections and
the four verification bundles; those are copied above. Historical links in
certified reports are preserved byte for byte.

The Stage 2a manifest still names the original paper paths. Its central-value
entries match the archived copies byte for byte. The older C1349 top-level
manifest pins the feasibility report at `68ac1107e`; the current report was
later updated at `3ed491722` and therefore does not match that older manifest.
The finite-matrix source manifest similarly pins earlier versions of the Tate
report and the paper diagonal-frame proof; its other entries, including the
eleven-section report, match the working tree. These historical manifest
differences predate this archive.
