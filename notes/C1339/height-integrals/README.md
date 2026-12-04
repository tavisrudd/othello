# Divisor-side diagonal height probe

Enter the pinned shell with `nix develop ~/src/ergodis/nix` from the Othello root. The Nix compiler must match the cached native Ergodis library. The same version number in rustup can give E0514. Supply PARI/GP 2.17.3 on PATH or set `GP` to its executable. The Python runs use the locally cached uv packages named in the wrapper.

```sh
bash notes/C1339/height-integrals/replay.sh
```

The wrapper verifies the manifest, runs native Ergodis on the degrees used for the anchor first, then checks the curve and torus controls, then reruns two independent seeded integrations. On the development host each 2,048-pair integration took about half a minute on a single CPU thread. The sampler evaluates the full projected B,B archimedean contribution for the algebraic anchor in the [report](../report--divisor-side-height-integrals.org). The printed standard errors measure between-pair scatter. They do not certify a digit of the integral.

| Files | What they check |
|-------|-----------------|
| [degrees.py](degrees.py), [output](degrees.stdout) | Ergodis ranks for sixteen Gram matrices, exact degree coefficients from integer exterior products, primality of the anchor degrees |
| [surface sampler](surface_sampler.py), [verification](surface_check.py), [certificate](surface-check.json) | Sixteen complex sheets per graph fibre, both markings, derivatives, transport back to the fixed frame and mixture sampling density |
| [ambient Green function](ambient_green.py), [controls](ambient_green_test.py) | Ewald heat integral with Haar probability, uniformization, periodicity, Euclidean singular coefficient and independent direct quadrature |
| [elliptic control](arch-control.md) | Period basis and a theta evaluation on two marked Fano lines, independently in PARI |
| [diagonal estimator](diagonal.py), [first batch](diagonal.stdout), [second batch](diagonal-holdout.stdout) | Signed surface-product expectation and independent unsigned area control |
| [finite places](finite.org) | Vertical-order normalization, split Tate and good-reduction comparisons and source-model caveats |

The new finite ranks reuse the Stage 3b native kernel. Ergodis and its Evolve search act on discrete data. The period integral, complex eigenvectors, implicit derivatives, elliptic logarithms and Gaussian quadrature require analytic operations; NumPy/SciPy and PARI compute those pieces. SymPy supplies coefficients to the previously pinned edge-map circuit. Every numerical output here is a check, including agreement of the importance sampler with its exact area moment. The geometric argument and the sign and volume normalization are in the report.
