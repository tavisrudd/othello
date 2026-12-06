# Computational verification

From the paper root, run `bash verification/replay.sh`. This verifies the
computational manifest and uses Python 3 standard-library rational interval
arithmetic to check the recorded singular cusp enclosures, integer separation,
periods, height determinant, the unique bounded candidate and the
square-class quotient. It
also checks retained finite-field rows and frame coefficients. It does not
independently prove the geometric identifications, certify the input transport
balls or reconstruct the certified L-value. `stage2f/candidates.org` fixes
the rational candidate domain and comparison convention.

Optional replay modes, also run from the paper root:

- `bash verification/replay.sh --profile` regenerates the exact rational Tate
  wall profile and quadrature and compares the entire JSON output. Python 3
  standard library suffices.
- `bash verification/replay.sh --comparison` regenerates the ball-arithmetic
  separation and comparison outputs using `uv`, python-flint 0.9.0 and SymPy
  1.14.0. It consumes the retained regular transport and L-value enclosures.
- `bash verification/replay.sh --singular` regenerates the two diagonal and
  mixed cusp enclosures and their controls with the same Python dependencies.
  These calculations are substantially slower than the default check.
- `bash verification/replay.sh --pari` independently regenerates the numerical
  PARI/GP symmetric-cube L-value; it needs PARI/GP on PATH. This is numerical,
  not the certified L-value enclosure.

`stage2a` and `stage2b` contain the source and lattice computations;
`stage2c` contains finite-height inputs; `stage2d/transport` contains regular
transport generators and outputs; `stage2e` contains exact wall and frame
inputs; `stage2f` contains singular transport and comparison. The retained
`stage2d/lvalue/sym3.cert` and local input record the native certified L-value
run; its native checker is the separately built FLINT-enabled Ergodis tool
and is not bundled. Its recorded enclosure is an input to the portable check.
Native Rust and Evolve generators and their recorded outputs are included for
inspection but require separately supplied Ergodis libraries and Evolve;
no native executable or service is bundled and the default replay uses none.

The derivatives and potential enclosures retain their recorded numerical data.
The native receipt uses a relative certificate filename and public script
descriptions identify the mathematics. The frame calculations in
`stage2d/criterion` and `stage2d/transport/assemble.py` use auxiliary
rational height frames, not the absolute frames determined by the cusp
limits. `stage2f/comparison.json` records the comparison. Its
`conditional_square_class` field evaluates the shape with the factor
12/39^2, whose exponent at 13 is -2. The paper uses the Dummigan–Watkins
exponent -1 and tests only primes at least 5: 13 times the matching rational
has no such prime factor.

Additional modes `--source` and `--regular` regenerate the source and regular
transport outputs, respectively, using pinned Python dependencies through
`uv`; temporary files use a private `mktemp` directory. The exact retained
certificate can be checked without native dependencies by the default replay:
`stage2d/lvalue/check-certificate.py` decodes its request fingerprint,
local input, mesh and trace coverage, derivative endpoints and native receipt.
This does not independently reproduce the native mesh or trace proofs.

For the native verifier, obtain the separately built `ergodis-tools` executable
with SHA-256 `9f88ee9025baebee1a5285a005ede7abf4c4860658e8715c6e306e66f83148dd`
and FLINT 3.6.0, then from the paper root run:

```sh
ERGODIS_TOOLS=/absolute/path/to/ergodis-tools bash verification/replay.sh --native-lvalue
```

The checker uses `sym3.local`, `sym3.cert`, the exact recorded curve, cutoff,
mesh and derivative inputs, and `--verify-traces`. For `--pari`, use PARI/GP
2.17.3. The manifest and `COMPUTATIONAL-SIZES.tsv` cover the bundled inputs and
outputs. These checks rely on the stated geometric and local-data inputs.
