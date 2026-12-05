# Computational referee packet, version 2

These are the archived submissions for the computational review. The commands below describe the submitted revision. To use the historical archive builder, run its copy in the extracted submission layout. The current draft ships its replay commands and sources directly in its verification directory.

This packet contains the verification directory and the manuscript source and Nix build files needed to build the PDF and run
`verification/check.py`. It does not contain the PDF or the public
Ergodis dependency. It checks arithmetic and replay inputs; it does not prove
the geometric coverage, imported theorems, or the three unevaluated archimedean means or the conditional leading-term formula.
The companion manuscript states those boundaries. There is no Lean coverage
claimed for these statements.

From the directory containing the archive, check the external digest, extract,
and verify every included file against the internal manifest:

```sh
sha256sum --strict -c sym5-fano-heights-computation-v2.tar.gz.sha256
tar xzf sym5-fano-heights-computation-v2.tar.gz
cd sym5-fano-heights-computation-v2
sha256sum --strict -c MANIFEST.sha256
python3 verification/check.py
```

Python 3.11 or later, `sha256sum`, and `tar` suffice for these commands.
To also build the PDF and check its warnings, run `make check` from the
extracted root; this uses the pinned Nix manuscript shell and may need network
access to fetch its inputs. The PDF is generated locally and is not in the
archive.
The manifest covers every payload file; it does not hash itself. The external
digest covers the complete compressed archive, including that manifest. The
archive generator uses sorted paths, zero timestamps and fixed ownership; run
`python3 verification/referee/make-archive.py` from the source tree to
reproduce it. Reproduction requires the same input bytes and Python's gzip
implementation. The generator excludes the archive and its external digest from the payload.

## Claim-to-input map

| Check | Input and replay | What it establishes and its boundary |
|---|---|---|
| Statement pins | `verification/check.py`, `claim-map.json`, `dependency-graph.dot`, `imported-sources.json`, `evidence.json`, manuscript TeX and `refs.bib` | Checks statement digests and links. The dependency graph does not check all proof steps or prove the cited mathematics. |
| Finite height coefficients | `verification/replay.py`, `data/full-anchors.txt.xz` | Reaggregates 11,520 recorded rows and 357,120 supports to 0, 0, 496/45. It does not establish coverage and multiplicity of the geometric charts. |
| Marked geometry | `wall/plane-witness.sh`, `wall/replay.sh --offsets`, `wall/control.sh --sample`, `crossing-example.py` | Regenerates the selected plane's Hensel jet and the 45 reciprocal squares, then checks a sample by a second scalar counter. Both counters use the same geometric chart inputs. `--all` and `--full` are longer checks. |
| Theta recovery | `data/section-rows.txt`, `data/other-sheet-rows.txt`, `theta/section-minors.txt`, `theta/other-sheet-minors.txt`, `theta/section-samples.txt`; `theta/replay.sh --line-inputs`, `theta/replay.sh` | The portable checker row-reduces retained matrices. Native replay regenerates line samples and minor certificates. The Python descent reconstructs the two residual evaluation sheets from sampled lines, torsion coordinates and multipliers. These certify residual ranks; the local lifting and invariant-section argument in the paper supply the characteristic-zero cofactor line. Neither determines the complex metric scales or evaluates point corrections. |
| Self-reciprocal fibre | `data/self_reciprocal_check.py`, `data/self_reciprocal_check.json`, `replay.py` | Reproduces the finite-field smoothness certificates. The CM height and real-interval claims also use the geometric proof and imported results. |
| Equation (9), local controls | `local/inertia.py`, `local/inertia.txt`, `local/torsion.py`, `local/torsion.json`, `local/README.md` | Checks Tate transvection and Frobenius minors at 11 and finite global-torsion congruence controls. The paper supplies the separate division-field and inertia arguments; the global determinant formula, coefficient-prime comparison, dyadic exponential volume and regulator remain separate inputs. |
| Period and recognition | `period.py`, `recognize.py`, `test-regulator.py`, `replay.py`, `data/` | Reproduces the stated interval arithmetic and synthetic boundary, overlap and recognition checks. The derivative interval is an imported input. No target regulator interval or leading-term equality is computed. |

For each selected sheet, the 14 line-sum rows are zero-based indices 0–13
in `data/section-rows.txt`; the chosen 15 columns are
`0,1,3,4,5,6,8,10,11,16,18,20,36,38,40`. The first fourteen
of those columns give a nonzero 14-by-14 minor. The row records in
`theta/section-samples.txt` identify the sampled lines after the denominator
filter: for z their sample IDs are `0,1,2,4,5,7,8,9,10,11,12,13,15,16`;
for w they are `0,1,2,3,4,5,6,7,8,9,10,11,12,13`. Adjoining the
first retained ambient row, index 17 for z and 20 for w, gives the rank-15
minor on these same columns. On sheet 1, rows 0–14 and these columns give
rank 15 for both sources. The sampled line coordinates and ordering appear
in `theta/generic-samples.txt` and `theta/reference-samples.txt`; the
full position witnesses and residue cofactor vectors are in the two
`*-minors.txt` files. These indices are zero-based.

## Build the public native dependency

The native drivers use the public Ergodis source snapshot
`144e0ea541ff0f092865586a0f91de892c11a929`. The snapshot is not part of this
packet. The following commands acquire it and enter its locked Nix compiler
shell; network access is needed for Git, Nix inputs and any uncached Cargo
crates. Choose paths outside the extracted packet:

```sh
git clone https://github.com/tavisrudd/ergodis.git ergodis-public
git -C ergodis-public checkout --detach 144e0ea541ff0f092865586a0f91de892c11a929
export ERGODIS_SOURCE="$(cd ergodis-public && pwd)"
export ERGODIS_BUILD="$ERGODIS_SOURCE/target"
nix develop "path:$ERGODIS_SOURCE/nix" -c bash
cd "$ERGODIS_SOURCE"
cargo build --locked --lib --no-default-features -p ergodis --target-dir "$ERGODIS_BUILD"
```

Stay in that shell, locate the single freshly built
`$ERGODIS_BUILD/debug/deps/libergodis-*.rlib`, and export its absolute path as
`ERGODIS_RLIB`. If there is more than one matching rlib, select the one from a
fresh target directory. Then change to the extracted packet directory and run:

```sh
bash verification/wall/plane-witness.sh
bash verification/wall/replay.sh --offsets
bash verification/wall/control.sh --sample
bash verification/theta/replay.sh --line-inputs
bash verification/theta/replay.sh
```

The final command also needs `uv` and network access or cached wheels for
SymPy 1.14.0 and python-flint 0.9.0, which it requests explicitly. The
native drivers and library must be compiled by the same Rust compiler; a
pre-existing rlib built outside this Nix shell can fail with Rust error E0514.
The portable check does not require Rust, Nix, `uv`, or those Python packages.
