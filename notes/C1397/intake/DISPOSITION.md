# Overall research summary and disposition

**Consolidated 8 December 2026.** This synopsis follows the archived mathematical claims and the cross-packet audit; it is not an additional independent proof review.

## 1. Evidence language

- **Standalone reviewed argument:** a mathematical proof in the packet not requiring the original geometric detector; the red-team review found no discrepancy in the specified proof loci. This is not external peer review.
- **Arithmetic with model inputs:** exact symbolic or finite computations and accompanying arguments; transfer to the elliptic tower or modular obstruction requires the stated source model and group identifications.
- **Conditional geometric consequence:** assumes a nonzero cycle realization, specialization/transport compatibility, or another original manuscript theorem not independently replayed here.
- **Bounded certificate:** establishes a finite enumeration or finite-state check with precisely stated scope. An exhaustive finite-state proof of all integer depths is different from a bounded height search, which cannot establish global rational-point exhaustion.
- **Open:** a mathematical or computational obligation remains unresolved. Recent AI-assisted announcements are not trusted premises in any of the packets.

## 2. Disposition of the eight packets

| Packet | Principal result | Disposition | Important remaining dependency |
|---|---|---|---|
| 01 — Selmer amplification | Abstract Artin-twist inequality, local comparison for odd symmetric powers, rank growth; depth-three exact Kummer rank 27 | Formal argument reviewed; computations replayed; actual cycle/Selmer results conditional | Original 3-adic image, nonzero rational Abel–Jacobi classes and specialization. Rank bounds are not exact total Selmer ranks. |
| 02 — Kummer tower | Full forward single-layer rank 3^n for every positive depth; exact cumulative selected-layer independence through n=12; opposite-parity joint separation | Arithmetic proof and exact finite-state certificates reviewed/replayed, conditional on the tower model | Original path and transport squareclass formula; full cumulative independence at all depths open. |
| 03 — Two-sided towers | Forward returns at multiples of 3 or 20; reverse orientation, odd-depth joint separation | Arithmetic verified on archived models; geometric realization conditional | Detector values at 23, 71, 653 and specialization; reverse even-depth separation incomplete. |
| 04 — Optimal fields | Exact degree minimization for a full signed-permutation representation, including arbitrary finite extensions; Galois/non-Galois contrast | Strongest standalone reviewed proof; extensive small-group checks | To apply to actual cycles, need the fully separated realized representation. Does not minimize the degree for a rank in the entire Selmer group. |
| 05 — Period-one detector | Unique admissible one-step prime 43, coefficient 17; explicit local and tensor functional | Local/tensor computations reviewed; partial detector reduction only | Four actual weighted fixed-line sums over F_(43²) not evaluated. Predicted line counts are not observed counts. |
| 06 — Exceptional descent | H1 squareclass and parity tests; genus-three symmetry and quotient descent; auxiliary coefficient-prime criterion; fixed-field resolvent reduction | Arithmetic/conditional source model; corrected Lemma 5.1 now explicit | Global H1/H7 rational points, modular cover subgroup identification, affine specialization and effective enumeration. |
| 07 — Level-three descent | E0(Q) has rank one and trivial torsion; global exclusion of d=31,93 recovery cases; H1 height 5,000,000 certificate | Global arithmetic conclusions on stated models; core replays and C++ comparison passed; bounded H1 exclusion only | Surviving d=1/3 reciprocal recovery case; H1 beyond bound; H4. |
| 08 — Cubic-field covers | Two explicit elliptic targets over Q(cuberoot(2)), with rank upper bounds 2 and 3 | Corrected conservative descent certificates and explicit maps; partial rational-point reduction | MW generators, saturation, p-adic rationality/transversality; sharpen second bound or change cover. |

## 3. Consolidated strongest numerical and structural claims

- Forward single-layer Kummer rank is 3^n for every n >= 1, under the stated path/transport model. At n=3 the normal path closure has degree 4,374 and the full signed layer has degree 587,068,342,272. Full cumulative independence through the selected depths 3, 6, 9, 12 gives ranks 27, 756, 20,439, 551,880. The later opposite-parity result gives a cumulative rank lower bound 3^n + 3^(n-3) for selected n >= 6, not equality at arbitrary n.
- Existing forward geometric returns at depths divisible by 3 or 20 retain their source detector assumptions. The arithmetic all-depth theorem alone does not activate geometric classes at all depths.
- The standalone optimal field theorem distinguishes the minimum degree for invariant dimensions of a specified representation from the minimum degree for arbitrary Selmer rank. At depth 3 the exact representation minima for r=1,2,3,4,9,27 are 54, 216, 432, 2,592, 82,944, 587,068,342,272 respectively.
- The period-one coefficient-17 test is r2 + 14 r3 + 3 r4 + 10 r5 != 0 (mod 17). The tensor functional is known; its value on the Fano cycle is not.
- The elliptic quotient E0: y²+y=x³+129x²+930x+6006 has E0(Q) ≅ Z according to the explicit descent. The two excluded twists are d=31 and d=93; the reciprocal relation connects d=1 and d=3. The latest rank-one sieve leaves six multiplier residues modulo 90,552,000: ±1, ±2, 45,276,000±1.
- The H1 local denominator restrictions are global necessary conditions. The independent bounded enumeration leaves only the CM values 0 and 1728 among rational j of naive height <=5,000,000 passing the filters. This is not a global H1 exclusion or a global height bound.
- The two cubic-field elliptic target rank bounds are <=2 and <=3. Only the first meets the necessary rank <3 inequality for the proposed elliptic Chabauty route. Neither rational-point enumeration is complete.

## 4. Dependency map (arrows denote use, not proofs of omitted inputs)

```text
Original source models / Galois image / transport formula
  |--> 01 Selmer formalism + 02 all-depth Kummer arithmetic
  |          |--> 03 two-sided returns --> 05 period-one local reduction
  |          `--> 04 exact field optimization (standalone abstract theorem)
  `--> 06 modular obstruction and affine resolvent reductions
             `--> 07 rank-one descent + H1 filters
                        `--> 08 two cubic-field elliptic covers

Original geometric Fano detector + specialization compatibility
  `--> actual nonzero primitive cycle classes
         `--> apply the 01–05 arithmetic and Selmer amplification

Global rational-point exclusions H1, H4, H7 + affine specialization control
  `--> remaining exceptional-set elimination (still open)

Higher odd symmetric powers
  `--> need new primitive geometric seeds, nonvanishing detectors,
       and a uniform independence/amplification mechanism.
```

Eliminating all three level-three subgroup obstructions is not enough by itself to remove the separate affine-specialization exceptions. Bounded-degree cofiniteness cannot by itself be promoted to universality by isogeny-orbit escape: the red-team proposition bounds the number of members of an isogeny class at fixed bounded algebraic degree using Serre's open-image theorem.

## 5. Priority and literature

The full evidence and exact read depth are in the historical audit, not a new search. Shnidman–Sweeting (arXiv:2612.00336v1, §13) is the closest comparison: the general use of isogeny towers and squareclass growth for Griffiths independence already occurs there. Schoen and Lilienfeldt are key precedents for higher-weight cycles. Standard local comparison, elliptic coverings, descent, Chabauty and ordinary isogeny volcanoes are not new methods. Do not claim priority for these general techniques. The specific primitive fifth-power construction, full layer independence, exact optimization and explicit obstruction reductions are the more precise candidate contributions. Alpöge, OpenAI and Anthropic materials were treated only as leads in the earlier work; no unverified announcement is required by the new packet arguments.

## 6. Next work by proof leverage

1. **Independent geometry:** freeze a source revision, independently evaluate the original weighted Fano incidence sums with two implementations, prove specialization/transport compatibility, then evaluate the four period-one sums over F_(43²). This is the largest shared verification dependency.
2. **Finish H7 arithmetic:** construct finite-index Mordell–Weil subgroups and saturation certificates for the cubic-field targets, sharpen the rank-three upper bound or change cover, perform and certify p-adic rationality enumeration, recover h and verify the original equations. Do not count a rank inequality as a point enumeration.
3. **Freeze standalone proofs:** extract Packet 04 as an independent theorem paper; make Packet 02's model assumptions immutable; perform independent mathematical review and a focused novelty search.
4. **Global H1/H4 and affine specialization:** seek proof-level global exclusions or explicit finite candidate lists; avoid inferring a height bound from the bounded sieve. Use a fixed-field effective Mordell interface only if independently justified.
5. **Higher odd weights:** seek a detected primitive Sym7 seed and generalize the geometric construction, then combine with the formal amplification mechanism. Exact height/leading-term and Euler-system goals need additional comparison, norm and integral arithmetic input.

## 7. Outstanding audit limits

The original geometric evaluations, original Sage/PARI/Magma computations, full source analytic-rank and regulator claims, and complete literature priority have not been independently certified. Some source reads were partial or retrieval failed; the historical source ledger is explicit about this. There is no external referee report or formal proof-assistant build. The consolidation verifies files and incorporates an existing correction, not the truth of all mathematical claims.
