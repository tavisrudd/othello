# Central-value streaming pilot at u = 3/2

The linked evaluator processed all indices through 10 million in 7.99
seconds of wall time and peaked at 6,496 KiB resident memory. It used the
central-value weight mesh for the full SYMPOW cutoff of 1,890,058,240.
A one-million-index window at the top of that range processed 46,861 primes
in 3.93 seconds and peaked at 24,080 KiB. The window contains only terms
whose largest prime lies in the window. Because the window starts above
half the cutoff, each such term is prime. The timing includes the segmented
prime sieve, trace, coefficient and both weight evaluations. [Measurements](pilot-measurements.tsv)

The conservative serial estimate is 2.63 hours on one thread. It multiplies
4 seconds per 46,861 primes by the exact count of 93,082,322 primes and adds
the 7.99-second prefix scaled by the ratio of cutoffs to budget the
composite contributions and sieve overhead. This counts prime work twice.
The high window already reserves the full square-root-sized tables.
The estimated per-worker peak is under 32 MiB. The parallel runner uses
eight single-threaded jobs at nice value +10, each with an address-space
limit of 180,000 KiB and a six-hour timeout. Full-cutoff parallel scaling
has yet to be measured. A pristine-source replay during the parallel run
reproduced both prefix sums exactly and measured 10.62 seconds for the
prefix and 5.06 seconds for the high window. Those rates imply 3.35 hours
under the same serial estimate.

## Model and numerical policy

The elliptic curve has model `[0,0,0,-3024,-26136]`, quintic conductor
317499070821433344 and root number +1. The central value here is the
uncompleted arithmetic L-function at s = 3. The ordinary and wiggle
weights come from SYMPOW 2.023.7 with the `5w1p8D0` recipe. The patched
prefix mode shortens the accumulation after weight setup. The upstream
`-bound` option rejects oversized recipes.
[Conductor and sign screen](../analytic/)

Ergodis evaluates the quadratic character census of the cubic at the small
good primes through 47. The stream checks those elliptic traces against
SYMPOW and uses SYMPOW's point-counting routines at the other primes.
The exact symmetric fifth prime coefficient for trace a at prime p is
a(a⁴ − 4pa² + 3p²). Rust computes it in signed 128-bit arithmetic and
converts the exact result once to binary64. Hasse's bound and the cutoff
keep the integer calculation within 84 bits. For every large prime the
stream compares its floating coefficient to SYMPOW's value within
16ε |a| (a⁴ + 4pa² + 3p²), where ε is the binary64 machine epsilon.
This checks the coefficient relative to the scale of the arithmetic,
including near cancellation. It is separate from the total weighted-sum error.

At the small good primes the linked evaluator also checks the reciprocal
local power series for prime powers up through 5,000. A separate checker
calls the Rust kernel through C and multiplies all six inverse linear
factors in ℤ[x]/(x² − ax + p). It verifies 550 small prime-power
cases over the full Hasse trace range for the tested primes and 54
large-prime coefficient conversions, including traces near the Hasse
boundary and primes near the full cutoff. Ergodis's character census has
linear space and running time in p, making it suitable for the small-prime
cross-check. The Evolve blind-holdout command operates on labeled scalar
observations. Its available synthesis interface supplies no numerical
weight or error evaluator for this problem.

The `p8` cutoff and test sum are numerical diagnostics. A certified central
value requires absolute bounds for truncation, weight approximation, and
rounding, plus an enclosure excluding zero to infer order zero. Agreement
of the two numerical sums alone cannot resolve a near-zero case.
[Independent coefficient-tail analysis](../central-error/)

## Partition and progress

The small block sums indices whose largest prime is at most
the ceiling of √M, including index one. A large-prime shard owns each
remaining index by its unique largest prime. Each such prime occurs to the
first power and its cofactor is below the square-root boundary. Each shard
therefore regenerates only the small cofactor coefficients and sieves
primes in bounded segments. The runner reads one shared weight cache
prepared by a preceding serial prefix. The merger requires a successful
exit for each worker, the intended disjoint ranges, two finite partial
sums per worker, and the expected large-prime count. The full range has
4,531 small primes and 93,077,791 large primes.

At cutoff 10 million, one smooth block and three large-prime shards counted
the same 664,132 large primes as the serial stream. Their merged ordinary
and wiggle sums differed from the serial sums by 8.3 × 10⁻¹⁵ and
6.1 × 10⁻¹⁴, respectively. The logs record the current segment's
starting prime, the cumulative prime count and partial ordinary weight
every five million candidate indices. The smooth worker records setup and
completion. [Prefix recombination control](pilot-control.tsv)

## Point-order factorisation repair

Two original full-run shards aborted during SYMPOW point counting. At
prime 94,775,777 the point-order multiple was 94,779,771 = 3 × 19 × 1,662,803
on the twist. At prime 793,193,719 it was 793,157,031 = 3² × 53 × 1,662,803
on the curve. After small factors were removed, both left the prime
1,662,803. The upstream Fermat test uses this same number as a base.
Its zero residue sent the prime to square forms factorisation (SQUFOF),
which exhausted its retry multipliers and read past the array. PARI
independently returned traces 3,993 and 36,689 and confirmed both
factorisations. [PARI control](check_point_orders.gp)

The repaired point-order path accepts positive integers through two
billion. It retains the small factor table and replaces the residual
primality decision with deterministic Miller–Rabin bases 2, 7 and 61.
Once the remainder is known composite, bounded trial division using
the existing prime table finds its first divisor. The code removes
all powers of that divisor and repeats. The discriminant factorisation
path still uses the upstream implementation.
[Jaeschke's primality bound](https://doi.org/10.2307/2153262)

The repair reproduces both prefix sums bit for bit, verifies five
factorisations including the two failures and checks both point traces
against PARI. At full cutoff it crosses the original failures in continuous
300,000-index windows. The first window processes 16,423 primes in 0.72
seconds and the second processes 14,544 primes in 0.98 seconds. The endpoint
window reproduces its earlier partial sums in 3.50 seconds at 24,072 KiB.
The worker launcher waits for every individual worker even if one fails.
A synthetic worker failure confirmed that the runner waited for all
three siblings before returning failure.
[Measurements](pilot-measurements.tsv)

## Replay

Use GCC 15.3.0, GNU make, Rust 1.95.0, Python 3, GNU coreutils, util-linux
and GP 2.17.3. The tested Ergodis static link used a prebuilt core rlib from
the private workspace release dependency directory. The native API used is
`ergodis::character_sum::PrimeMultiplicativeCharacter`. Point
`ERGODIS_RLIB` to a compatible prebuilt rlib with the dependent libraries
adjacent. Use the local pinned toolchain if linking fails with a compiler
metadata mismatch. The source tarball SHA-256 is checked before extraction.
[SYMPOW 2.023.7 Debian source archive](https://deb.debian.org/debian/pool/main/s/sympow/sympow_2.023.7.orig.tar.bz2)

From this directory, set `PILOT_ARCHIVE` to that archive, `PILOT_BUILD_DIR`
to a new absolute cache path, and `GP` to the GP executable. Run
`bash build_pilot.sh`. Set `PILOT_BINARY` to
`$PILOT_BUILD_DIR/sympow-2.023.7/sympow` and `PILOT_CACHE` to an absolute
directory ending in `sympow`. Copy the standard `5d0` data into that
directory's `datafiles` subdirectory. The pilot used the following weight
inputs. Paths in this block are relative to `datafiles`.

    ef08efa764ede6cfee2bc9b6b91ba1f38ad8b0b2c6cf39e25e699bd5feea88e9  P05EM.txt
    6e0c4ad26a578649ed19a000282617a162ade0e98316ffdc91d17ce3fd426013  P05ES.txt
    5460f4cf21df95dbb32412d4d03c358b2da204b97ec32e32f713a8f18137d4c3  param_data

Run the independent checker and warm the weight cache in a serial prefix,
then replay the numerical partition and high-window timing.

    gcc -shared -Wl,-u,pilot_sym5_prime -Wl,-u,pilot_sym5_prime_power \
      -o "$PILOT_BUILD_DIR/libcoefficients.so" \
      "$PILOT_BUILD_DIR/libtrace_library.a" -lpthread -ldl -lm
    python3 check_coefficients.py "$PILOT_BUILD_DIR/libcoefficients.so"
    "$GP" -f -q check_point_orders.gp </dev/null
    PILOT_FACTOR_CONTROL=1 PILOT_PREFIX=10000000 \
      bash time_range.sh "$PILOT_BUILD_DIR/prefix"
    bash run_shards.sh prefix "$PILOT_BUILD_DIR/prefix-shards"
    PILOT_PREFIX=1890058240 PILOT_HIGH_START=1889058240 \
      bash time_range.sh "$PILOT_BUILD_DIR/endpoint"

The full run uses the same binary and warmed weight cache. The output
directory must be new. Each shard's timing log records wall time, user CPU
time, peak resident memory and exit status. The numerical result is the
merger's output.

    timeout -k 3s 6h bash run_shards.sh full "$PILOT_BUILD_DIR/full-shards"

Replay results depend on the linked libraries, SYMPOW's point counting and
weight data, and binary64 arithmetic. Machine wall times can vary. The
exact arithmetic checker verifies the coefficient formulas independently.
