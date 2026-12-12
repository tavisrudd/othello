# C1445 · All congruence images at six and the K3 obstruction

11 December 2026 local. Continuation of skewness-distribution §9 and §§10–11. The proof is in papers/skewness-distribution/congruences.tex. No numerical computations, external classification or new priority assertion. Every group comparison below uses the reduction of the integral strict group, since the alternating form itself vanishes modulo 2, 3 and 5.

## Publication verified

Released 2026-12-12 06:43:22 UTC. The concept DOI 10.5281/zenodo.25112671 now resolves to v0.4.0, 10.5281/zenodo.25114681. GitHub tag f62a6a0. The Zenodo versions endpoint returned v0.1.0 through v0.4.0. Fetched the deposited archive, verified MD5 5a9e948c96bf26b2fc61dca901273b44 and compared its entire 26-file path set and contents against the local tagged Git objects. All matched.

## Resolution of the bad primes

The one-dimensional quotient the integral group fixes is the cyclic order-ten group of coinvariants. Over each prime power choose a pair of the actual vanishing cycles lifting a plane basis, namely $a,e$ away from five and $b,d$ at five. Both associated elementary parameters are units. This produces the entire plane group with zero shear, so the shear directions are exactly the radical components of the five displacements. The resulting image is the stabilizer of the quotient map. Its index is $\gcd(N,10)^2$, simultaneously at every modulus, giving congruence level 10 and index 100. In particular the index at every power of three is one. The quotient of rank two and the integral action of rank four are different.

## Mystery ledger · ej + tt

1. Settled. Why no obstruction at three despite a factor of 30 in the form. The nonprimitive projected direction of the central generator gives displacement ideal three. The sole sum relation then kills the full three-primary factor of the coinvariants.
2. Settled. The period map identifies the kernel on the radical with $10d\Z+4iL\Z$. Inside the K3 tubes this imposes divisibility by five on pairings. The extra factor two comes from the half-class. Successive period indices are $5,2,60$.
3. Settled. The primitive norm-twenty tube also represents the obstruction to splitting at the third cusp modulo four. The cusp generator is $PAB_0$ and has projective width three. A scalar pushout with values $x,y$ on $S_3,S_4$ splits over this cusp exactly when $x+2y=0$ modulo four. The value on the norm-twenty tube is $3x+2y$, its negative modulo four.
4. Open beyond this release. The integral index for equal sample sizes from seven on remains undetermined. The six-sample proof uses a rank-two quotient and a full elementary pair at each prime. No automatic higher-rank inference follows.

## Checks

Two independent hand derivations checked the local images and the integral extension. One obtained the quotient row $(6,5,0,-5,-6)$, three times the displayed row modulo ten. The other checked the third stabilizer by abelianization and the cusp widths by the ten cosets. The projective group has index ten, the linear quotient index twenty and the congruence closure in the rank-four integral strict group index one hundred.

## Release and review

- The comparison used the verified v0.3.0 PDF (N) and the 33-page J draft (SHA-256 `84d8b3c0232382f492635d5914d79496ba6dee8d3b138735cb17a3766195f28d`). Both independent blind readers preferred J, recommending minor revisions. The specialist gave 98% confidence in the choice and checked the prime powers, coinvariants, extension and cusp criterion. The adjacent reader found N easier to enter, approved the lattice chain and wanted precise reading paths. Neither reported a substantive mathematical defect. Both took the imported K3 classification as given. External novelty has not been assessed.
- Separated the fourth vector from the density symbol, made the six-sample restriction explicit in the abstract, added the extension result in the opening, restored the full proof dependencies in the reading path and distinguished membership in the kernel from divisibility in the radical. Retained the independent good-modulus proof in §9 for now. Checked the rendered pages and the new arithmetic statements. The first build needed a standard math alphabet in place of an unavailable one.
- Authority `bfd14f6a8` and `9503e6be2`. The release PDF SHA-256 is `80244cbe3450696ed846a1d287778e83258a065f98c42a3103ac0aadbbb1c738`. Source `make update` and `make check` passed, both scoped export plans and audits had 23 files and zero findings, no verification SHA256SUMS. Checked the unchanged AI assistance text verbatim in source and README against conference-noise-metastability and sym5-griffiths-density before each sync. No changes to protected citation, author or license. README, portfolio and Zenodo abstracts match.
- Local standalone `b72db1c` then `f62a6a0` with lightweight `v0.4.0`. Clean mirror `make check` reproduced the PDF, compared to source byte for byte. Final verified 26-file digest `991a8e9d79f2551514244d2f0a2295918744fec85233cf56d53d41d712c11e56`. Local portfolio `75fd4d0`. Author review and publication remain Tavis's. No remote writes, no public action, no change of concept DOI.
