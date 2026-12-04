# Numerical leading term of the symmetric fifth power of 176c2

PARI/GP gives \(L''(\operatorname{Sym}^5 E,3)\approx 40.146791234285556808022366842666\) and the Dummigan–Watkins period \(\Omega_{\rm DW}\approx 1.704312048946235204257912808881\). The ratio \(L''(3)/(2\Omega_{\rm DW})\) is approximately 11.77800487273092113792998774925.

The two PARI/GP runs check the central derivative estimates, the Dummigan–Watkins period and the period-normalized leading coefficient. The certificate is `replay.stdout`. Its `precision_check` row contains, in order, the second derivative, half of that derivative, the positive real period, the absolute primitive imaginary period, the Dummigan–Watkins period, and the normalized leading coefficient. The runner requires agreement between the 128-bit and 176-bit working precisions at 30 fractional places for the first five entries and at 29 fractional places for the ratio, which has 31 significant digits. The runs round the ratio differently at the 30th fractional place. The printed extra digits show the change between runs. The coefficient counts are PARI’s estimates from `lfuncost`. This is a numerical precision check without a rigorous error enclosure.

## Inputs and conventions

- The minimal model is `ellinit([0,-1,0,-77,289])`, of discriminant −340736. On the tilted lattice computed by PARI, the basis has a positive real generator \(w_1\) and a second generator \(w_2\) with real part \(w_1/2\). The script checks this shape. The real and anti-real sublattices have primitive generators \(w_1\) and \(2w_2-w_1\), respectively. Indeed, the vanishing real part of \(a w_1+b w_2\) requires \(2a+b=0\).
- `lfunsympow(E,5)` uses the motivic variable \(s\), with center \(s=3\). The script differentiates the analytic continuation of the Euler product over finite primes. Paper B §6 gives conductor \(N=2^{12}11^5\), sign \(+1\) and the completion \(N^{s/2}\Gamma_{\mathbf C}(s)\Gamma_{\mathbf C}(s-1)\Gamma_{\mathbf C}(s-2)L(s)\), with \(\Gamma_{\mathbf C}(s)=2(2\pi)^{-s}\Gamma(s)\). The corresponding real gamma shifts in PARI are `[-2,-1,-1,0,0,1]`. Paper B also checks them using separately constructed Euler factors. [Paper B replay](../../../papers/sym5-fano-selmer/verification/sym5_feq_scan.gp)
- The Dummigan–Watkins representative used here is \(\Omega_{\rm DW}=\Omega_+^6|\Omega_-|^3/(2\pi)^3\), with the primitive periods just described and the archimedean component factor recorded separately in the normalization ledger. The numerical quotient uses the Taylor coefficient \(L''(3)/2\).
- PARI's theta functional-equation check at the noncentral argument \(t=11/10\) reports the defect on a base-two bit scale. The runner requires at most −90 at 128 bits. It also requires the absolute residuals of \(L(3)\) and \(L'(3)\) to be less than \(10^{-30}\) at 128 bits and \(10^{-43}\) at 176 bits. These checks rely on PARI's symmetric-power Euler coefficients and numerical algorithms. The two precision runs use the same implementation. The vanishing residuals are consistent with the exact order-two result in Paper B.

## Replay

From the Othello repository root, with a 64-bit PARI/GP 2.17.3 and GNU coreutils on `PATH`:

```sh
bash notes/C1339/verification/replay.sh --check
```

Set `GP` to the path of a PARI/GP 2.17.3 executable when needed. The check compares fresh stdout byte for byte with the certificate and verifies `SHA256SUMS`. To emit fresh certificate bytes, use `--stdout`. The runner uses one PARI thread, a 3 GB PARI stack maximum and a 3,920,000 KiB process address-space limit. Each precision run has a 300-second timeout.

| File | Bytes |
| --- | ---: |
| `sym5-leading-term.gp` | 2152 |
| `replay.sh` | 1033 |
| `replay.stdout` | 1394 |
