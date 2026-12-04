# Inspection of the packing enumeration (Paper B), 2026-12-03

Findings of an inspection sub-agent (its own write was blocked; recorded here
by the coordinator from its final report). Diagnostic scripts were left in the
session scratchpad and are not part of the record.

## (a) Archive certificate implements the lemma

The index-bound certificate is the archive's `hecke_unit_separation.py` with
`hecke_unit_shell.c`, result `hecke_unit_separation.json` (41,368,797 vectors
passing every pruning step, survivors +-1, about 143 s). It builds the rounded
form G, LLL-reduces it (det +-1 checked), takes an exact LDL^T, and the C
program runs the recursion of Lemma 4.16 (`lem:directed-fp`) line by line:
one-sided distances, slack equal to the sum of the L_j (twice what is needed),
rounded-down diagonals and box bounds, the pruning test, sign reduction,
overflow asserts, and a residue test correct for negative C remainders. It
tries every k with `continue` rather than an early exit: correct, slower. No
defect found. The audit's independent floating count (32,660,259) lies below
41,368,797, as the relaxation requires.

## (b) The "spurious-guard error" is a bug in the audit's own guard

The run that wrote `enum.firstrun.log` used an earlier `enum.gp` whose guard
tested `denominator(content(zk))%p==0`. For a vector of polynomials `content`
returns the polynomial 1 and `1 % p` as a polynomial is 0, so the guard fired
for every prime. Both real conditions hold (48 roots modulo 67033 and 88607;
neither prime divides the basis denominators). GP 2.17.3 prints "skipping
file" and continues, so only the guard loop was cut short; the enumeration was
complete and the conclusion is unaffected.

## (c) The slow rerun was stuck, not slow

The later edit that fixed the guard also changed a print to
`factor(lcm(...))`. That lcm has 414 digits; after removing factors below
10^7 a 388-digit composite remains, which does not factor in practice. The
rerun (PID 1497869) never reached `forqfvec`: one thread at 99.5% CPU, 5.7 MB
resident. Inputs are byte-identical to the committed copies, so precision,
stack, threads, input lattice and host load are ruled out. The audit's
statement that the rerun was "otherwise identical" is wrong.

## (d) Status of the first-run log

A valid floating cross-check, not the certificate; its provenance is weak
because it came from an uncommitted script version that `SHA256SUMS` pairs
with a different committed `enum.gp`.

## Recommended fixes

- Audit script: drop `factor()` from the print; keep the lcm guard; use
  `quit(1)` rather than `error()` on guard failure; print a final `DONE`.
  Stop PID 1497869; rerun (about 15 minutes); replace the log; regenerate
  `SHA256SUMS`; correct the audit's "in progress" note.
- Archive, optional hardening: have the C program check end of input; assert
  that 65731 does not divide the basis denominators; record a SHA-256 of the
  survivor list.
- Manuscript: no change needed; optionally say that 41,368,797 counts vectors
  passing every pruning step, which is why it exceeds the exact count.
