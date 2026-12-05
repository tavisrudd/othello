# Verification and replay

Run commands from the paper directory. `make release-check` builds the manuscript, checks warnings and portable certificates, compares the tracked PDF byte for byte with a fresh build at the pinned `SOURCE_DATE_EPOCH`, and runs the fast Green replay. It uses Nix, Python 3.11 or later, GNU Make and `uv`; the Green replay installs the versions in `verification/green/requirements.txt`. For the portable finite checks alone run:

```sh
python3 verification/check.py
(cd verification && sha256sum --strict -c SHA256SUMS)
python3 verification/crossing-example.py
```

The portable checker verifies the statement pins and evidence links, then reaggregates 11,520 recorded wall rows and 357,120 support contributions. It obtains coefficients 0, 0 and 496/45. It row-reduces the retained theta matrices, reproduces the CM fibre smoothness certificates and period enclosure, and tests the bounded recognition comparator. These checks take the geometric charts and row generation as inputs; the manuscript gives the coverage, multiplicity and lifting arguments.

The Green calculation has a separate replay:

```sh
uv run --no-project --with-requirements verification/green/requirements.txt python verification/green/replay.py --fast
uv run --no-project --with-requirements verification/green/requirements.txt python verification/green/replay.py
```

The fast command uses stored complex Green balls and rechecks their downstream arithmetic; the full command recomputes the mixed and diagonal continuations. Both check the supplement's integrity and compare regenerated outputs with retained certificates. Append `--pari` to either command to reproduce the independent PARI/GP comparison; this also requires `gp`. The numerical result is conditional on the integral-source, mixed-frame and diagonal-frame geometric identifications stated in the manuscript. The raw Haar means \(r_{ij}\) and archimedean contributions \(a_{ij}=-r_{ij}/7680\) are distinct; only the second diagonal receives the finite contribution. The comparison with the earlier numerical \(\kappa\) does not prove rationality or a leading-term equality.

## Native geometric replays

The native drivers use the public Ergodis source snapshot `144e0ea541ff0f092865586a0f91de892c11a929`. The source is not included here. With network access for Git, Nix inputs and uncached Cargo crates, choose a directory outside this paper and run:

```sh
git clone https://github.com/tavisrudd/ergodis.git ergodis-public
git -C ergodis-public checkout --detach 144e0ea541ff0f092865586a0f91de892c11a929
export ERGODIS_SOURCE="$(cd ergodis-public && pwd)"
export ERGODIS_BUILD="$ERGODIS_SOURCE/target"
nix develop "path:$ERGODIS_SOURCE/nix" -c bash
cd "$ERGODIS_SOURCE"
cargo build --locked --lib --no-default-features -p ergodis --target-dir "$ERGODIS_BUILD"
```

Stay in that shell, locate the freshly built `$ERGODIS_BUILD/debug/deps/libergodis-*.rlib`, and export its absolute path as `ERGODIS_RLIB`. Use a fresh target directory if more than one rlib matches. The native drivers and library must use the same Rust compiler. Return to the paper directory and run:

```sh
bash verification/geometry/replay.sh
bash verification/wall/plane-witness.sh
bash verification/wall/replay.sh --offsets
bash verification/wall/control.sh --sample
bash verification/theta/replay.sh --line-inputs
bash verification/theta/replay.sh
```

The geometry replay checks dyadic data, the family and the marking. The wall commands regenerate one marked plane and the offset squares, then use an independent scalar counter on a sample. The theta commands regenerate the line samples, minor positions and residual cofactor vectors, and reconstruct the residual evaluation matrices. The final theta command also needs `uv` and either network access or cached wheels for SymPy 1.14.0 and python-flint 0.9.0. The [replay index](replay-index.org) lists further public commands and their scope.

For the full wall table, `bash verification/wall/replay.sh --full` regenerates all rows; `bash verification/wall/control.sh --all` checks the 62 reciprocal orbit representatives using a second integer implementation on the same charts. These longer computations default to one worker, with at most twelve via `HEIGHT_WORKERS`. The counters do not independently establish the geometric coverage of those charts.

## Statement coverage

The [claim map](claim-map.json) pins all fourteen theorem-like statements, including the conditional Green proposition and the open problem. Formal coverage is absent throughout. The [dependency graph](dependency-graph.dot) records statement-level dependencies; it does not check every proof step. The [source registry](imported-sources.json) records conventions, and the [evidence registry](evidence.json) identifies arithmetic checks and their inputs.
