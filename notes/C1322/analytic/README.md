# C1322 analytic: conductor and sign of L(Sym^5 E, s), E = 176c2

Supports `lem:sym5-local` and `lem:sym5-analytic` of the Sym^5 Fano–Selmer paper
(`papers/sym5-fano-selmer/sections/06-analytic-order.tex`; ledger row B14).

The manuscript derives the local factors of Sym^5 E at 2, 11 and infinity by hand:
at 2 from the decomposition Sym^5 σ_2 ≅ σ_2 ⊕ σ_2 ⊕ χν ⊕ (χν)^{-1}, where σ_2 = χ ⊗ σ'
with χ the character of Q_2(i)/Q_2 and σ' the tame representation of the twist E' of conductor 44.
The two inputs taken from Tate's algorithm are the conductor exponents a_2(E) = 4 and
a_2(E') = 2. Both scripts use PARI/GP 2.17.3 (`nix shell nixpkgs#pari`), deterministic.

| File                     | Claim checked                                                                         |
|--------------------------|---------------------------------------------------------------------------------------|
| `sym5_local_data.gp`     | Local data of E and E'; the twist decomposition's conductor exponents at 2 for Sym^n, n = 1..8, and global signs for odd n = 1..9, against `lfunsympow` |
| `sym5_local_data.out`    | Its output; last lines `... agree ...: 1`                                             |
| `sym5_feq_scan.gp`       | L-function built from point counts and the hand-derived bad factors; functional-equation defect for conductors 2^a 11^b near 2^12 11^5 and both signs |
| `sym5_feq_scan.out`      | Its output: only 2^12 11^5 with sign +1 passes (defect 2^-58, all others ≥ 2^-4)      |

Replay (each well under two minutes; the scan needs about 2 GB of PARI stack):

```sh
cd notes/C1322/analytic
nix shell nixpkgs#pari --command gp -q sym5_local_data.gp < /dev/null 2>/dev/null | diff - sym5_local_data.out
nix shell nixpkgs#pari --command gp -q sym5_feq_scan.gp  < /dev/null 2>/dev/null | diff - sym5_feq_scan.out
sha256sum -c SHA256SUMS
```

What is independent. `sym5_feq_scan.gp` uses neither PARI's local conductor nor its root-number
routine: its Euler factors are computed from a_p at good primes and the factors at 2 and 11 are
those derived in the text. A numerical functional-equation test is evidence, not proof; the proof
is the derivation in `lem:sym5-local`. The coefficient comparison with `lfunsympow` checks that
PARI's bad Euler factors agree with the hand-derived ones. `sym5_local_data.gp` compares the
predictions of the twist decomposition with PARI's separate `lfunsympow` computation for other
symmetric powers as a control.
