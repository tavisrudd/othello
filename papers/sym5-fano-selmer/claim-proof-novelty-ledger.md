# Claim, proof, and novelty ledger

Status of this ledger: draft scaffold. It is the single home of every novelty
statement for this paper (`notes/literature-audit-conventions.md`, "Novelty
text has one home"). **No novelty or priority statement exists for this
paper.** The internal referee records that no priority sentence appears in
the notes and that one needs an audit first; `literature-audit.md` lists the
searches required.

Review verdicts are those of the internal cold referee
`notes/C1308/2026-12-01-fable-cold-referee-report.md` (sections C1 to C4; its
recommendation was major revision with the two headline claims treated
separately) and of `notes/C1308/2026-12-01-referee-response.md`. There has
been no external referee and no Lean formalization.

Version plan. In v1 the theorems are computer-assisted and cite the existing
certificates as external verification artifacts. In v2 each decisive number
has an independent second route, and wherever a structural argument is known
it is the proof of record. "Depends on computation" says whether the claim
would be unproved today without the certificate.

Scope. Held back from this manuscript: the mirror-field descent, the
Fricke-seed family over the field of the square root of 94, and the
Heegner-point computations.

## Summary

| ID  | Label                      | Claim in brief                                                      | Review verdict                     | Depends on computation |
|-----|----------------------------|---------------------------------------------------------------------|------------------------------------|------------------------|
| B1  | `thm:selmer-basis`         | A and B form a basis of the integral seven-adic Selmer lattice      | no error found; probably correct   | yes                    |
| B2  | `prop:sym5-projector`      | The Fano cycle is null-homologous with class in the symmetric fifth | step checked in the basis proof    | no                     |
| B3  | `prop:reciprocal-pair`     | Two rational cycles on one E^5, integral at seven                   | sampled                            | partly                 |
| B4  | `prop:graph-functional`    | Frobenius-graph functional on unramified classes                    | no error found                     | no                     |
| B5  | `prop:arithmetic-diagonal` | Functional computed by weighted fixed-line counts                   | no error found; write-up requested | no                     |
| B6  | `prop:independence`        | Rows (0,1) and (3,*) at 23 and 97; determinant 4 modulo 7           | credible; one fragile point        | yes                    |
| B7  | `prop:griffiths`           | Independence modulo algebraic equivalence                           | standard                           | through B6             |
| B8  | `prop:local-conditions`    | Local conditions at 2, 7, 11 and elsewhere                          | checked by hand                    | no                     |
| B9  | `prop:induced`             | Residual representation inside an induced module                    | checked by hand                    | no                     |
| B10 | `prop:unit-kernel`         | Four unit directions, two equations, kernel of rank two             | architecture checked               | yes                    |
| B11 | `prop:class-number`        | Class-number identity and unit-index bound                          | checked by hand                    | yes                    |
| B12 | `prop:hecke-value`         | Certified enclosure of the octic Hecke value                        | set-up checked; not replayed       | yes                    |
| B13 | `thm:upper-bound`          | Selmer dimension at most two, no Riemann hypothesis                 | credible; architecture checked     | yes                    |
| B14 | `thm:analytic-order`       | Central order of the symmetric fifth L-function is zero or two      | accepted; certificate replayed     | yes                    |
| B15 | `rem:conditional-order`    | Exact order two                                                     | not established; conditional       | n/a                    |

## Rows

Paths are relative to the repository root. The C1308 manifests list file names
relative to `notes/C1308/`. SHA-256 values are those recorded in the manifests
on 2026-12-02.

### B1 `thm:selmer-basis`

- Statement. For E: y^2 = x^3 - x^2 - 77x + 289 and T = Sym^5 T_7(E)(-2), the
  two reciprocal Fano cycles A, B form a basis over the seven-adic integers of
  the inverse image of the Bloch–Kato group in the cohomology unramified
  outside 2, 7, 11 and infinity.
- Proof source. `notes/C1308/report--176c2-basis-reader.org` (an include list
  over the dated reports); outline in `notes/cubic-threefolds/findings.org`
  `#basis`.
- Review. "I found no mathematical error. I regard the Selmer basis theorem
  as probably correct and as a computer-assisted theorem." Weakest links
  named: the exact zero at 23, the octic value not replayed by anyone
  independent, and no cross-check between cycles and descent.
  "Unconditional" means no Riemann hypothesis and must be accompanied by
  "computer-assisted".
- v1 proof route. Certificate-backed: rows B6, B10 to B13, then freeness and
  Nakayama.
- v2 target route. Same architecture with the four controls of
  `sections/07-computational-checks.tex`; the cycle-against-descent
  comparison (B6 against B10) is the most valuable.
- Computational supplement. See B6, B10, B11, B12.
- Novelty. None stated. Positioning required against Buhler–Schoen–Top
  (symmetric cube), Collino–Naranjo–Pirola (Fano cycle) and known Bloch–Kato
  results for symmetric powers, none of which has been read for this paper.
- Open gaps. Editorial integration into one proof; unified notation;
  independent mathematical review; the audit.

### B2 `prop:sym5-projector`, B3 `prop:reciprocal-pair`

- Statement. The alternating projector with denominator 5! selects the
  symmetric fifth power and is integral at seven; the half-traces of the
  marked cycles at z = -11 and w = 729/z descend to the rationals on one E^5.
- Proof source. `notes/C1305/report--fifth-symmetric-power.org`;
  `notes/C1308/report--reciprocal-pair.org`. Neither was opened for this
  scaffold; statements are from the dated summary and the findings outline.
- Review. Integrality at seven of projectors and half-traces is step 1 of
  the basis proof, which the referee read without objection.
- v1 and v2 proof route. Structural.
- Note on the companion paper. The targeted audit
  (`notes/C1311/report--fourier-priority-audit.org` `#bridge`) corrects an
  earlier suggestion: the basis claim does **not** depend on the integral
  Künneth projectors of the companion paper. The symmetric projector needs
  p > 5 (coefficient 1/5 on a tensor with four equal letters), and complex
  algebraicity of projectors supplies neither that nor descent to the
  rationals. The manuscript cites the companion in one remark, for context.
- Open gaps. Check the statements against the two reports.

### B4 `prop:graph-functional`, B5 `prop:arithmetic-diagonal`

- Statement. Intersection with two Frobenius graphs and pushforward gives a
  linear functional of the unramified local class; on a Fano cycle it is a
  weighted count of lines fixed by twisted Frobenius.
- Proof source. `notes/C1308/report--rational-pair-97.org` `#graph-functional`;
  `notes/C1307/report--frobenius-intersection.org` `#geometric-pairing`;
  `notes/C1308/report--marking-and-detector.org`.
- Review. Followed by the referee, no error found. Concerns: proof spread
  over two task folders in compressed steps; no direct-intersection control;
  the two verifiers share the line enumerator and cup-product translation.
- v1 proof route. Structural, as in the reports.
- v2 target route. One theorem with a complete proof and explicit
  coefficient rings; one direct intersection at a small prime as a
  cross-check.
- Computational supplement. Calibration (degree sixteen, pairing scale four)
  from the C1307 code.
- Open gaps. Self-contained write-up; direct control.

### B6 `prop:independence`, B7 `prop:griffiths`

- Statement. Rows (0,1) and (3,*) modulo seven at 23 and 97; determinant 4.
- Proof source. `notes/C1308/report--rational-pair-97.org`.
- Review. Credible; one fragile point: the determinant is independent of the
  missing entry only because the entry of A at 23 is an exact zero, with no
  confirmation from a second fibre.
- v1 proof route. Certificate-backed: `notes/C1308/rational_pair_97.py`
  (`417db5fad58d963424a1d65e01899daab690b22fa9039fbb51061cc85bba417d`) with
  `notes/C1308/rational_pair_97.json`
  (`db5077876b404d861fa2da6e80c063dbd20d159957a4a2db8ede389f1bf15930`),
  manifest `notes/C1308/rational_pair_97.sha256`. Size: line counts on two
  cubics at two primes.
- v2 target route. Compute B at 97 or a full row at a third prime; no
  structural argument predicts the rows.
- Depends on computation. Yes.
- Open gaps. Remove the dependence on a null output.

### B8 `prop:local-conditions`, B9 `prop:induced`

- Statement. Vanishing of local cohomology away from seven; the finite part
  at seven; residual cohomology at 2 and 11; the exact sequence
  0 → T/7 → Ind χ → W ε^3 → 0 and surjectivity of the mod-seven image.
- Proof source. `notes/C1308/report--seven-adic-selmer-descent.org`;
  `notes/C1308/report--selmer-and-central-value.org`.
- Review. Checked by hand by the referee.
- v1 and v2 proof route. Structural.
- Computational supplement. None needed.
- Open gaps. Precise definitions of χ and W in the manuscript.

### B10 `prop:unit-kernel`

- Statement. The ordinary condition at seven and a global moment condition
  measured at 65731 leave a rank-two kernel on four unit directions.
- Proof source. `notes/C1308/report--conditional-selmer-basis.org`
  `#unit-kernel`; `notes/C1308/report--selmer-descent-unit-tests.org`.
- Review. Architecture checked, including the unit rank and an internal
  sanity check (one moment coordinate vanishes identically on the units).
- v1 proof route. Certificate-backed: bundle `notes/C1308/selmer_basis.sha256`,
  including `selmer_unit_basis.py`
  (`ce121cb5886ec69eb888eed2c537eb2ae2fadd4679980f186fabee1eaa45cec2`) and
  `selmer_unit_basis.json`
  (`b6f8047fe009eb460d9aff8b73a6313050007c558f8aecffba7ece183a7e11c6`). Size:
  unit computations in the fields of the descent (a degree-48 field in the
  findings outline).
- v2 target route. None structural known; cross-check against B6.
- Depends on computation. Yes.

### B11 `prop:class-number`, B12 `prop:hecke-value`, B13 `thm:upper-bound`

- Statement. The relative class-number formula with unit index 290709 and
  certified index bound 22776299 leaves one admissible rational value in the
  enclosure [0.859331516345, 0.859331530000] of the squared modulus of the
  octic Hecke value at one; both faithful seven-class components vanish; the
  Selmer dimension is at most two.
- Proof source. `notes/C1308/report--relative-class-number.org`;
  `notes/C1308/report--hecke-value-estimate.org`;
  `notes/C1308/report--unconditional-selmer-basis.org`.
- Review. Class-number step, capitulation at 2 and 3, covolume identity,
  packing bound and the analytic set-up checked by hand. The decisive
  integral was **not** independently replayed; the two quadratures share the
  prime stream, the moment table, PARI and Arb.
- v1 proof route. Certificate-backed:
  `notes/C1308/hecke_unit_separation.sha256` (including
  `hecke_unit_separation.json`,
  `fb7fcfbca50928fa982e43f29f9d6c1fac91973b1bb924524192131d823a56e7`) and
  `notes/C1308/hecke_value_integral.sha256` (including
  `hecke_value_integral.json`,
  `c831175429a96f43ee0c534712a4739379edb23bcb2f5e365aa75a3a2a9d6d76`). Size:
  two native programs and a stream of about twenty-one million primes; the
  stream and moment table are recorded as hashes only.
- v2 target route. Independent evaluation of the Hecke value to nine digits
  by another code path (admissible values are 3.8e-8 apart). No structural
  proof of the vanishing of the two components is known.
- Depends on computation. Yes.
- Open gaps. Independent replay; state where the large intermediates live or
  that they are regenerate-only, with expected run time.

### B14 `thm:analytic-order`

- Statement. Entire, even functional equation, 40.146611 < L''(3) <
  40.146971; order zero or two.
- Proof source. `notes/C1308/report--selmer-and-central-value.org`; outline
  in `notes/cubic-threefolds/findings.org` `#analytic`.
- Review. Accepted; certificate replayed byte for byte.
- v1 proof route. Certificate-backed: `notes/C1308/central_derivative.py`
  (`3a9e1bf2e47090a3b664e620d09d5b3c114c68e76d48d6617e1ed913e9f6bee7`) with
  `notes/C1308/central_derivative.json`
  (`e3249c60b76c8a819e22d175b542286eb1e5e739471f097e68a4987d8a222242`).
- v2 target route. Same; a certified numerical bound is the natural proof.
- Depends on computation. Yes. Imports automorphy of the symmetric fifth
  power (Newton–Thorne, as named by the referee; not yet read).

### B15 `rem:conditional-order`

- Statement. Exact order two, conditional on the localized cohomology
  comparison for unitary groups of rank six and seven at the levels used and
  on the transfer of Peng's reciprocity law to the integral boundary class.
- Proof source. `notes/C1308/report--localized-comparison.org`;
  `notes/C1308/report--joint-frobenius-and-period.org`;
  `notes/C1308/report--order-two-at-29.org`.
- Review. "Unproved. I found no error." Must not enter a manuscript as a
  theorem. The response settles two specific objections (the second place
  above 349; applicability of Lee's theorem) and leaves the localized
  comparison at 29 open.
- v1 and v2. A conditional remark only.
- Open gaps. Specialist verification; publication status of every
  automorphic input; cache and hash the preprints used.
