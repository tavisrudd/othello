# Verification and replay

Run commands from the paper directory. `make release-check` builds the manuscript, checks warnings and portable certificates, compares the tracked PDF byte for byte with a fresh build at the pinned `SOURCE_DATE_EPOCH`, and runs the frame transcripts, fast Green replay, analytic endpoint checks and arithmetic checks. It uses Nix, Python 3.11 or later, GNU Make and `uv`; the Green replay installs the versions in `verification/green/requirements.txt`. For the portable finite checks alone run:

```sh
python3 verification/check.py
(cd verification && sha256sum --strict -c SHA256SUMS)
python3 verification/crossing-example.py
```

The portable checker verifies statement pins, registry links and file hashes, then reaggregates 11,520 recorded wall rows and 357,120 support contributions. It obtains coefficients 0, 0 and 496/45. It row-reduces the retained theta matrices, reproduces the CM fibre smoothness certificates and period enclosure, and tests the bounded recognition comparator. These checks take the geometric charts and row generation as inputs; the manuscript gives the coverage, multiplicity and lifting arguments.

The Green calculation has a separate replay:

```sh
uv run --no-project --with-requirements verification/green/requirements.txt python verification/green/replay.py --fast
uv run --no-project --with-requirements verification/green/requirements.txt python verification/green/replay.py
```

The fast command uses stored complex Green balls and rechecks their downstream arithmetic; the full command recomputes the mixed and diagonal continuations. Both check the supplement's integrity and compare regenerated outputs with retained certificates. Append `--pari` to either command to reproduce the independent PARI/GP comparison; this also requires `gp`. The [frame comparisons](frames/README.md) supply the geometric interpretation of the integral source and of the mixed and diagonal arithmetic frames. They were examined in three separate focused reads. The continuation program takes these comparisons as mathematical inputs. The raw Haar means $`r_{ij}`$ and archimedean contributions $`a_{ij}=-r_{ij}/7680`$ are distinct. Only the second diagonal receives the finite contribution.

The [analytic enclosure](analytic/README.md) computes the derivative and primitive period independently of the regulator. The [arithmetic supplement](arithmetic/README.md) gives the small-prime saturation and local factors. The [five-primary index certificate](five-index/README.md) checks the two fixed lines on each marking at 181, their elliptic logs and tangent weights, and the coefficient kernel used in the global dual comparison. For the heights of the named cycles, the bound uses the marked branch derivatives and the mixed and diagonal arithmetic frame comparisons proved in the paper. It gives $`|\kappa/(Rq_0)-1|<5.08\times10^{-45}`$. Rationality and equality of the quotient with the proposed center remain open.

The [characteristic-eleven singular-locus certificate](geometry/eleven_singular.md) verifies a minor of a degree-six Jacobian matrix. Together with interpolation at seven points this proves that the six displayed geometric nodes exhaust the singular locus. The optional native rank calculation uses the same matrix builder.

The [exceptional open at eleven](exceptional-open/README.md) has a geometric smoothness certificate and an exact check of the signed four-coordinate degrees. Together with the moving-probe argument they give all local source-pair lengths over the smooth open. The separate arithmetic proof excludes contributions at the four punctures. Gluing the good and Tate models identifies the compact cup with this intersection. The mixed target calculation proves the three remaining Gauss-content equalities using [the two strict dyadic discs](dyadic-mixed/README.md), [the integral ternary models](ternary-mixed/README.md) and [the chordal chart at seven](frames/seven-secant.txt).

The [good-anchor checks](diagonal-anchors/README.md) verify the primitive chordal equations and type-II pair degrees in both CM orientations. The [Tate-box checks](diagonal-nodes/README.md) verify all sixty pair saturations and all forty-five partial boxes, with independent wrap counts on the stated sample. The manuscript proves the all-traits specialization and general wrap formulas. Both portable replays are part of the release gate.

## Native geometric replays

The native drivers use the public Ergodis source snapshot `144e0ea541ff0f092865586a0f91de892c11a929`. The source is not included here. With network access for Git, Nix inputs and uncached Cargo crates, choose a directory outside this paper and run:

```sh
git clone https://github.com/tavisrudd/ergodis.git ergodis-public
git -C ergodis-public checkout --detach 144e0ea541ff0f092865586a0f91de892c11a929
export ERGODIS_SOURCE="$(cd ergodis-public && pwd)"
export ERGODIS_BUILD="$ERGODIS_SOURCE/target"
nix develop "path:$ERGODIS_SOURCE/nix" -c bash
cd "$ERGODIS_SOURCE"
mkdir -p "$ERGODIS_BUILD"
cargo build --locked --lib --no-default-features -p ergodis \
  --target-dir "$ERGODIS_BUILD" --message-format=json > "$ERGODIS_BUILD/cargo-artifacts.jsonl"
export ERGODIS_RLIB="$(python3 - "$ERGODIS_BUILD" <<'PYTHON'
import json
import sys
from pathlib import Path

target = Path(sys.argv[1]).resolve() / "debug"
with (target.parent / "cargo-artifacts.jsonl").open() as messages:
    reported = {
        Path(filename).resolve()
        for line in messages
        for message in [json.loads(line)]
        if message.get("reason") == "compiler-artifact" and message["target"]["name"] == "ergodis"
        for filename in message["filenames"]
        if filename.endswith(".rlib")
    }
matches = [
    path for path in (target / "deps").glob("libergodis-*.rlib")
    if any(path.samefile(artifact) for artifact in reported)
]
if len(matches) != 1:
    raise SystemExit("Expected one matching Ergodis rlib under debug/deps")
print(matches[0])
PYTHON
)"
test -f "$ERGODIS_RLIB"
```

The driver needs the hashed library in `debug/deps` because its parent also contains the transitive dependencies. The native drivers and library must use the same Rust compiler. Stay in the compiler shell, return to the paper directory and run:

```sh
bash verification/geometry/replay.sh
bash verification/wall/plane-witness.sh
bash verification/wall/replay.sh --offsets
bash verification/wall/control.sh --sample
bash verification/theta/replay.sh --line-inputs
bash verification/theta/replay.sh
```

The geometry replay regenerates the recorded dyadic, family and marking controls. The wall commands regenerate one marked plane and the offset squares, then use the scalar counter on the worked row. The theta commands regenerate the line samples, minor positions and residual cofactor vectors, and reconstruct the residual evaluation matrices and the selected-sheet acceptance trace. The final theta command also needs `uv` and either network access or cached wheels for SymPy 1.14.0 and python-flint 0.9.0.

`bash verification/wall/replay.sh --full` regenerates the ZZ, ZW and WW tables. `bash verification/wall/control.sh --all` independently recomputes zero-wall crossings and all 31 anchors on each of 62 WW orbit representatives. The scalar counter uses the common marked atlas and orbit partition, reads the pole degrees from the full table, and compares its anchors with that table. These longer computations default to one worker, with at most twelve via `HEIGHT_WORKERS`. The scalar driver creates and removes a temporary directory under `HEIGHT_SCRATCH`, defaulting to `TMPDIR` or `/tmp`. Give the scratch root as an absolute path.

## Geometry and the wall evaluator

The finite-place section supplies chart coverage and multiplicity. Its opening identifies the cited results under the bibliography key `Rudd`. The wall replay evaluates the resulting formulas on marked charts.

| Input | Mathematical source | Replay and comparison |
| --- | --- | --- |
| Five marked maps and their transports | Rudd, Definition 2.3 and Proposition 2.4 for the residual-line maps, and Lemma 2.2 and Definition 2.10 for the Vélu and reciprocal transports. The final coordinate change to the common elliptic curve is given in the finite-place section. | `edge` in [hensel_ramified.rs](wall/hensel_ramified.rs) evaluates the raw rational formulas and transports. `evaluate` checks the resulting based points against the common Weierstrass equation. |
| Base values | The marked maps are translated by their values on the marked base line. The fifth raw formula is exceptional at that line, where the origin is fixed by the cited convention. | `based` subtracts four stored raw base values per marking, in two equal pairs, after transport to the common curve. These constants can be recovered by evaluating the four regular formulas at the base line and applying the stated transport. The fifth value is the elliptic origin, so the generic fifth output needs no translation. |
| Cell directions | The finite-place section determines the primitive vectors from the special-fibre geometry. It calibrates their lengths using the imported root-star polarization and minimal-class formula. | `surfaces` in [full.rs](wall/full.rs) builds the 15 first-cubic squares from the length-six vectors and reads the reciprocal squares from the marked corner data. It computes the reciprocal sides modulo six and checks their rank and fourth vertex. |
| Plane and component offsets | The finite-place proof uses constancy on the connected smooth locus and the tangent branches in the chosen Tate orientation. | [segre_offsets.rs](wall/segre_offsets.rs) lifts the stored line witnesses, evaluates the marked maps, and compares the resulting offsets to those stored with the 15 plane and six other component witnesses. |
| Secant corners | The finite-place proof gives the opposite matching planes and the signed pair of triple indicators for each of the 45 node pairs. | `check_node_pairs` finds the opposite matchings and signs. [replay.sh](wall/replay.sh) compares the component and node-pair records with [marked-incidences.txt](wall/marked-incidences.txt), and [squares.awk](wall/squares.awk) constructs the four corners from those records. |

## Retained evidence

The [evidence registry](evidence.json) records what each current command regenerates. The version 2 referee packet included the dyadic and family summaries as retained files and omitted their generators. The current supplement includes the [geometry replay sources](geometry/). The textual specialization and tame descent give the dyadic proof. The integration pilot data and generators are outside the supplement. Their numerical observations and model-based cost estimates serve as context. The period reconstruction takes the analytic derivative interval as an imported input. The [replay index](replay-index.org) collects the current commands and records these boundaries.

## Other fibres and the CM anchor

The companion draft *Selmer Rank in a Symmetric Fifth-Power Family* gives the progression, density theorem and Selmer independence at 3/2. For the archived measurements, the [graph bundle](family-graphs/README.md) checks the rows at 167 and 223 on the rational fibre $`u=3/2`$. The [specialization replay](family-transfer/README.md) transports the published rows at 23 and 97 to $`u=78/25`$ and checks the Frobenius and root-number data for both fibres. Each pair gives a Selmer lower bound of two. The same seed measurements at 23 and 97 and the Frobenius test at five enter the progression and density-one proposition. Its universal good model at seven and its specialization argument are proved in the manuscript.

At $`u=3/2`$, the certified symmetric-fifth central value lies in $`[-4.251303,4.251293]\times10^{-10}`$ with PARI local data and a cutoff of 20 billion. The fast replay checks the stored endpoints and trace coverage. Full regeneration and independent trace verification use the external FLINT-enabled evaluator. [Central-value certificate and commands](family-central/README.md)

The [CM anchor replay](cm-anchor/) computes the target curve and the signs of its three Hecke factors. Its derivative evaluations give numerical evidence for three simple zeros. The projector and height identities are derived in the manuscript.

The [diagonal gauge calculation](diagonal-haar/README.md) evaluates the type-II and chordal residues and the logarithmic coefficient at the two poles of the parameter. The manuscript identifies the absolute Haar mean by comparing the two equal slopes on the parameter line.

The [ternary diagonal calculation](ternary-diagonal/README.md) checks the raw marked base coordinates, both ordinary charts and the scalar conversion. The proof on the fine supersingular chart in the paper supplies the uniform support and the interpolation between endpoint orders.

The [closed dyadic disk calculation](dyadic-diagonal/README.md) verifies the normalized good equations, formal two-division cubic and marked ordinates. The manuscript extends the actual kernel and the weighted cycles across the disk and both anchors. Run `bash verification/dyadic-diagonal/replay.sh --check` for the portable replay.

## Statement coverage

The [claim map](claim-map.json) pins the theorem-like statements, including the Green enclosure, the certified analytic comparison and the open problem. Formal coverage is absent throughout. The [dependency graph](dependency-graph.dot) records statement-level dependencies; it does not check every proof step. The [source registry](imported-sources.json) records conventions, and the [evidence registry](evidence.json) identifies arithmetic checks and their inputs.

For the fibre at 3/2, the portable check combines the finite coefficient matrix with the two-contour Green enclosures, the integral period and the certified ordinary second derivative. The bundle also gives separate commands for the analytic recomputations. [Second-fibre inputs and replay](family-heights/README.md)
