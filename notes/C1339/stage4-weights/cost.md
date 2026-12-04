# Cost of the pilot and remaining finite-place weights

**Measured extrapolation.** The three-division formula requires at most 65,472 nonzero anchor evaluations per marking pair across all three entries. At the measured single-core rates, the segment-intersection work for those anchors is approximately **1.7 core-hours**. Running four marking pairs independently gives **6.8 core-hours** for that work. The complete signed calculation has not run. These estimates exclude scheduling, constructing and checking the final three certificates, and any savings from sharing repeated geometry across markings. [Derivation of the 31-anchor formula](three-division.md).

## Work counted

Each source-square pair gives a four-parameter box \(b+A[0,1]^4\) in the length-six torus. For a nonempty coordinate subset \(S\), intersect it with a generically translated segment of direction \(v=1_S\), for \(-2\leq t\leq2\). The deck sign acts on the segment and its displacement; the relative signed permutation acts on the second source. A transverse zero at \(t\) contributes \(-|\det[A,-v]|(2-|t|)\). Poles contribute with the opposite sign. This tent-weight integral of the slope jumps equals \(F(2v)+F(-2v)-2F(0)=2F(2v)\) in the zero-vertex normalization. A rank-deficient system contributes zero after generic displacement. Endpoints carry zero tent weight.

There are 15 source squares for \(z\), 45 for \(w\), 32 deck signs, and 31 nonzero anchors. Each trial below is one box pair, deck sign and anchor. The three published orbit counts group means, so a coordinate permutation within an orbit only permutes the 31 anchors and their known weights.

| Entry | Representatives | Box pairs per representative | Trials per marking pair | Median µs/trial | Projected single-core minutes |
|---|---:|---:|---:|---:|---:|
| \(zz\) | 568 | 225 | 126,777,600 | 3.08 | 6.5 |
| \(zw\) | 976 | 675 | 653,529,600 | 3.26 | 35.5 |
| \(ww\) | 568 | 2,025 | 1,140,998,400 | 3.18 | 60.4 |

The [measurement harness](anchor_cost.rs) exercised 4,960 trials per entry, covering all subsets and deck signs in five deterministic groups of square pairs and relative coordinate transformations. The exact candidate counts were 213,180, 79,104 and 21,923, respectively, with 1,831, 355 and 75 accepted hits. The tent-weight checksum was 6,998,144. The fixture includes an independently specified interior intersection of known multiplicity. The characteristic-number correction in the mean formula only needs a maximal-minor sum, at most one index calculation per signed box outside the anchor loop.

Across six interleaved rounds on one pinned CPU, the envelope from the minimum and maximum measured rates was 1.67–1.79 core-hours per marking pair. This measures host variability on a fixed sample. Different square pairs or relative permutations could change the fraction of transverse systems and the runtime. The harness times the determinant and adjugate, exact period bounds, hit tests and witness checksum after geometry loading. It does not compute any complete signed height entry.

## Performance checks

- **Proper cycle.** On the 45 actual reciprocal squares, preserving both infinitesimal displacement signs and the entire index histogram, coordinate-specific period bounds reduced the median instruction count for the repeated local control from 4.21 billion to 113 million. The full-period control changed from 5.80 billion to 167 million. Peak RSS for the local counter was about 2.1 MiB. The period-loop specializations have no out-of-line calls. Repeated traversals asserted zero allocations.
- **Anchor kernel.** Six interleaved rounds paired the tight coordinate bounds with a retained control padded by one period in every coordinate. Both arms returned the same accepted hits and checksum. For the 14,880-trial sample, tight bounds retired 1.02 billion instructions versus 1.21 billion for the padded control. The period scan allocates nothing and its optimized loop has no calls. Peak process RSS was about 2.3 MiB. The run includes the cost of constructing exact five-by-five systems, which does not occur in a prepared coefficient scan.
- **Supplied determinants.** The original degree-142,848 [Fermi estimate](../ergodis-kernel--signed-image-weights.org) budgeted 4.36 MiB for 142,849 prepared rows and 2.9–14.3 ms per scan. A measured prepared scan took about 0.14 ms; coefficient valuations are computed before that clock. The end-to-end univariate control, including input, combining coefficients and emitting the text certificate, took about 0.01 s at 17.2 MiB RSS. Preparation and recovery of a five-variable implicit equation were outside that estimate. The geometric pilot bypassed recovery of that equation.
- **Validation boundary.** The retained controls share the pinned compiler and library. The profile script collects instructions, cycles, branches, branch misses and separate cache events. It also records symbol profiles and disassembly for the valuation, minor-product and period kernels. The reported extrapolation uses the actual geometric segment workload. No software-ranking or parallel scaling inference is made.

From Othello run `nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-weights/profile.sh`. The [replay](replay.sh) separately checks the exact outputs and hashes. The degree-142,848 and geometric period-loop estimates are recorded before their implementations in the [kernel specification](../ergodis-kernel--signed-image-weights.org) and the [intersection estimate](intersection-fermi.md).
