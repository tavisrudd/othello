# Reproduce the dossier

Run commands from the extracted root. Keep new outputs outside the bundle to preserve the release manifest. The runner uses only the Python standard library for orchestration.

```sh
python 07_reproducibility/reproduce.py verify
python -m pip install -r 07_reproducibility/requirements.txt
python 07_reproducibility/reproduce.py certify --output ../conference-checks
python 07_reproducibility/reproduce.py build --output ../conference-builds
```

- `verify`: checks the file manifest. From `90_archive/original_deliveries/`, also run `sha256sum -c ../../06_audits/01_red_team_I-IV/input_sha256.txt` to verify the original audited inputs.
- `certify`: runs unique final exact finite-check scripts for I, III, IV, V and the independent audit, plus the restricted SOS diagnostic (not a completeness proof). Identical copies of earlier checkers are retained. Mixed exact/numerical checks in II are in `experiments`.
- `build`: compiles all seven reading PDFs (including the overview) twice, using retained TeX and figures in a temporary copy. Requires pdfLaTeX and standard TeX Live packages, including TikZ. PDF bytes may change with metadata and package versions.
- `experiments`: reruns optional floating-point and mixed numerical experiments, using `--output ../conference-experiments`. The `lift` mode runs the original relatively expensive unsigned-lift experiment separately; the historical audit replay was interrupted. Commands accept a per-process `--timeout`.

`build_logs/` records the corrected-edition and overview rebuilds. Historical exact and numerical outputs remain beside the scripts; the earlier audit's independent checks and replay logs are under `06_audits/01_red_team_I-IV/replay/`. `editorial_patches/` holds exact TeX differences against the original audited inputs. The package does not promote numerical experiments or finite checks into independent proofs of the analytic theorems. No Lean project was produced.
