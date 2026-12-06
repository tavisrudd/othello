# The symmetric-fifth central value at the fibre $u=3/2$

For $E:y^2=x^3-3024x-26136$, the certificate gives
$L(\mathrm{Sym}^5 E,3)\in[-4.251303,4.251293]\times10^{-10}$
using the local data below. The interval contains zero. The exact order
of vanishing is open.

## Checking the certificate

From the paper root, run

```sh
bash verification/family-central/replay.sh
```

This fast check uses Python 3 and GNU coreutils. It verifies the manifest,
matches the certificate's request hash to the curve, local input and
evaluation parameters, and reads the binary64 endpoints as exact rational
numbers. It checks the published decimal enclosure against those endpoints
and the number of good primes against the two trace-check records. The
640-byte [certificate](central-value.cert) has SHA-256
`a68e703ce6472892c40b5aa12e010ae7114ed1a73ba806a84c2aa39f3eb97167`.

The committed run used $M=20{,}000{,}000{,}000$. At smoothing parameter
one the truncated sum has absolute value at most $3.3\times10^{-11}$,
including rounding and kernel error. The tail allowance is at most
$3.922\times10^{-10}$. The final lower endpoint is
$-4.251302317\ldots\times10^{-10}$,
so the published lower endpoint rounds outward. The certificate also
contains the wider enclosure for smoothing parameter $1.25$.
[Decoded endpoints](enclosure.txt) · [Tail calculation](tail.txt)

The input from PARI/GP 2.17.3 is the conductor $317499070821433344$,
root number $+1$, real gamma shifts $(-2,-1,-1,0,0,1)$ and Euler
denominators $1,1,1-T$ at $2,3,29$. The gamma shifts also follow from
the Hodge numbers. The analytic inputs are the symmetric-fifth
functional equation and the good-prime Frobenius bound. Ball arithmetic
controls the kernel evaluation and its remainder. A divisor-sum bound
controls the omitted tail. [Local input](sym5.local)

All 882,206,713 good-prime traces through the cutoff were checked using
a second method. Below 1,000 the checker counts points directly. At larger
primes it uses exact point orders and the Hasse interval. The first record
covers the prefix through 1,890,058,240. The second covers the half-open
range $[1{,}890{,}058{,}240,20{,}000{,}000{,}001)$. The common boundary
is composite. The prefix record also includes a full certificate replay
and direct kernel-cell checks at that smaller cutoff.
[Prefix checker](prefix-check.txt) · [Extended trace checker](trace-extension.txt)

## Regenerating the calculation

Use the external Ergodis `symmetric-power-l` evaluator with FLINT 3.6.
In the evaluator workspace, with its pinned Rust toolchain active, build
the binary with

```sh
scripts/cargo-host build --release -p ergodis-tools --features flint
```

From the paper root, set `ERGODIS_TOOLS` to the absolute path of this
executable, or put `ergodis-tools` on `PATH`. The commands below read
the local input and certificate relative to the script.

```sh
bash verification/family-central/full-replay.sh tail
bash verification/family-central/full-replay.sh value
bash verification/family-central/full-replay.sh check
```

The tail command evaluates only the tail bound. The value command
regenerates the certificate and compares all 640 bytes. Generation took
about 70 minutes on eight threads. [Production timings](production-times.txt) The full checker regenerates the
certificate, compares it byte for byte, checks kernel cells by a separate
ball integral, and verifies traces with `--verify-traces`. The two retained
trace records document the checked prefix and independent trace extension.
At the larger cutoff the archived runs were generation and trace verification. Full regeneration and checking are separate from the fast
release gate. [Exact commands](full-replay.sh) · [File hashes](SHA256SUMS) · [Byte counts](BYTES)

## Earlier truncated sums

The two SYMPOW smoothings at 1,890,058,240 terms gave approximately
$-2.74\times10^{-9}$ and $-4.05\times10^{-9}$. Both lie outside the
certified enclosure. The fast replay also checks their historical shard
partition and sums. [Recorded sums](merged.txt)
