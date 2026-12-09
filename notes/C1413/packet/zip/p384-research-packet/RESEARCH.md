# Cheap obstruction certificates for P-384 fixed-base multiplication

**Working research note · 8 December 2026**

## Abstract

We investigate whether the announced P-384 BoringSSL assembly specialization can be improved by changing the mathematical computation rather than tuning instructions alone. A signed odd radix-64 recoding represents every nonzero nonce up to sign using 64 independently selected affine points. An exact carry-state calculation establishes that the P-384 group order has a unique representation even when digits may be omitted, and that this representation has full support. This excludes exceptional additions throughout every proper subtree of a fixed-base addition tree. We characterize universally safe root partitions in terms of signs of subsets of the order's digits, obtaining 621,795,050 unordered safe partitions and minimum safe tree depth seven. A level-wise affine evaluation using Montgomery batch inversion then gives a reduced arithmetic operation count for sufficiently large batches. We also establish a restricted table-size lower bound and identify a published half-delta divstep bound as a candidate for faster inversions. Exact certificates and reference-point experiments are included. No production performance claim or novelty claim is made.

## 1. Motivation and baseline

The reported patch specializes P-384 field arithmetic and point operations on x86-64 and AArch64, following P-256 nistz. Its fixed-base table uses 65 width-six Booth rows of 32 affine points each (2080 points). Inversions use 19 batches of 60 Bernstein–Yang divsteps on platforms supporting 128-bit integers. The prime's sparse structure is already exploited in Montgomery arithmetic.

Reported one-thread ECDSA signing latencies (microseconds; source: [supplied patch description](sources/boringssl-patch-description.txt)):

| CPU | Generic | Assembly + addition chains | Assembly + divsteps | Generic / final |
|---|---:|---:|---:|---:|
| Apple M5 Pro | 218.9 | 25.4 | 16.5 | 13.27x |
| NVIDIA Grace | 363.4 | 48.3 | 31.3 | 11.61x |
| Intel Xeon 8562Y+ | 339.4 | 43.7 | 29.7 | 11.43x |
| AMD EPYC 7642 | 553.1 | 54.9 | 38.7 | 14.29x |

These are external reported results, not measurements made here. The exact new assembly source was unavailable. The principal research opportunity is to derive a cheap structural certificate permitting more flexible point schedules than those usually considered, and then optimize whole schedules with architecture-specific costs.

This is in the spirit of the broader mathematical research programme: follow the object, seek inexpensive witnesses, prove admissibility independent of runtime inputs, and compile the resulting theorem into reusable computational freedom.

## 2. Setting and recoding

Let the P-384 field prime and group order be

$$p=2^{384}-2^{128}-2^{96}+2^{32}-1,$$

```
n = FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52973 (hex)
```

Let G be the standard generator of order n. ECDSA signing with nonce 0 < k < n, private scalar d and message representative h computes r = x([k]G) mod n and s = k^{-1}(h+rd) mod n (with the standard rejection rules for zero r or s).

Set B=64 and W=64. Let D={-63,-61,...,-1,1,...,61,63} and D0=D ∪ {0}. Choose k' = k if k is odd, otherwise n-k. Then k' is odd, 0 < k' < n, and x([k']G)=x([k]G). **The original k must still be used for scalar inversion in ECDSA.** If the full point is needed, restore the sign. The zero-scalar case is not within this theorem's signing-nonce domain.

Define a=(k'+B^W-1)/2 and express it in ordinary radix B with W digits a_i. Set d_i=2a_i-(B-1). Summing yields

$$k'=\sum_{i=0}^{W-1}d_iB^i.$$

Indeed, 2a−(B−1)Σ B^i=2a−(B^W−1)=k'. Every d_i belongs to D and is nonzero. The correspondence is bijective between D^W and the odd integers from −(B^W−1) through B^W−1; ordinary radix expansion of a proves uniqueness in the all-nonzero case. To precompute, store [(2j+1)B^i]G for j=0,...,31 and i=0,...,63, using sign negation on selection. This costs 2048 affine points or 192 KiB at 96 bytes each, compared with 2080 points or 195 KiB for the patch (raw coordinates only, before alignment/metadata).

The recoding itself is not the novelty sought; the exceptional-case analysis specific to the group order is.

## 3. The cheap order certificate

For d ∈ D0^W define F(d)=Σ d_i B^i. If j is the highest index of a nonzero digit, then

$$|d_j|B^j\ge B^j>(B-1)\sum_{i<j}B^i=B^j-1.$$

Thus F(d)≠0 for any nonempty support and its sign equals that of d_j. Moreover |F(d)|≤B^W−1<2n. The only possible nonzero multiples of n are ±n.

### Lemma (finite certificate)

Exactly one d ∈ D0^64 satisfies F(d)=n, and its support is all 64 positions.

The low-to-high digit vector is

```
 51 -27  19 -15  13 -21 -41 -57
 45 -13 -17  31 -25   3 -53 -45
-13  -9 -31 -57  25  61  29  11
 -9  17 -33  33  13 -51  55  49
 63  63  63  63  63  63  63  63
 63  63  63  63  63  63  63  63
 63  63  63  63  63  63  63  63
 63  63  63  63  63  63  63  63
```

**Verification.** Start with the state (r,w)=(n,0) having multiplicity 1. For 64 rounds, for each digit t ∈ D0 with r≡t (mod B), propagate the multiplicity to ((r−t)/B,w+1[t≠0]). Merge identical states by addition. This is exact: every path encodes one digit vector satisfying the successive low-place congruences, and residual zero at the end is equivalent to F(d)=n. The terminal counts by weight are {64:1}. Negating gives the analogous result for −n. This check examines a tiny collection of states instead of 65^64 vectors. The original script implements this residual recurrence; the independent dependency-free checker uses forward prefix congruences and records frontier sizes in the JSON certificate. This is a computational finite lemma, not a claim of machine-checked formal proof.

### Theorem 1 (universal proper-subtree safety)

For any valid recoded nonce and any nonempty proper subset S of window indices, the partial scalar s_S=Σ_{i∈S}d_iB^i is nonzero modulo n. For disjoint nonempty subsets A and C with A∪C proper, s_A±s_C are nonzero modulo n.

**Proof.** Each expression is an element of F(D0^64) with nonempty proper support: the difference flips the sign of the C digits. Positional dominance excludes zero over the integers; the magnitude bound excludes multiples with absolute value ≥2n; and the lemma excludes ±n because they require full support. QED.

Since G has order n, corresponding curve points are nonidentity and the two inputs are neither equal nor inverse. For the Jacobian formulas, this is precisely the condition that the projective Z values and the x-coordinate difference in common affine scale are nonzero. It permits the usual incomplete addition formulas with no runtime exceptional-case check. This conclusion is valid for *every* proper subtree of every binary addition tree, not just a serial schedule.

## 4. Exact characterization of the root

Let e be the unique order vector. For an unordered partition {A,C} of all 64 indices into nonempty sets, write n_A=Σ_{i∈A}e_iB^i and n_C=n−n_A. Neither is zero by dominance. At least one is positive. At the root s_A+s_C=k' ∈ (0,n), so the result is neither identity nor a multiple of n; proper-subtree safety already excludes identity operands. The only possible exceptional root is equality of its two points, i.e. s_A−s_C=±n.

### Theorem 2 (necessary and sufficient condition)

The root partition is safe for **all** valid nonzero recoded signing nonces if and only if exactly one of n_A,n_C is negative.

**Proof.** If equality of the operands occurs, then the full signed vector with digits d_i on A and −d_i on C represents ±n. By the lemma it equals ±e. Consequently the positive nonce must be k'=|n_A−n_C|. If one subset sum is negative, this exceeds n because n_A+n_C=n. Contradiction. Conversely if both subset sums are positive, 0<|n_A−n_C|<n: the difference is nonzero and odd since n is odd. Choose the sign of e on A and its opposite on C so that the resulting sum is this positive nonce. By uniqueness of full-support recoding, these are its actual digits. Its root difference equals ±n, so the operands coincide on the curve. QED.

This also gives a concrete counterexample for every unsafe partition, not just a yes/no test.

### Corollaries for P-384

The top order digit e_63=63 is positive. Orient each unordered partition by designating the subset not containing index 63 as A. Then the root is safe exactly when the highest index of A has a negative order digit. For each negative digit at i there are 2^i such subsets. Thus

$$\#\text{safe partitions}=\sum_{i:e_i<0}2^i=621795050.$$

The largest negative index is 29, so the negative subset has size at most 30. One safe partition is A={0,...,29}, C={30,...,63}, of sizes 30 and 34. A binary tree with depth six and 64 leaves would have two 32-leaf subtrees at its root, which is impossible for a universally safe partition. The 30/34 split allows depth 1+max(ceil(log2 30),ceil(log2 34))=7. Hence seven is the exact minimum safe depth. No claim is made that depth alone predicts machine-level speed.

A sequential schedule ending with the top window has both order subset sums positive. Its explicit counterexample (hex) is

```
f80000000000000000000000000000000000000000000000389cb27e0bc8d220a7e5f24db74f58851313e695333ad68d
```

It is k'=2 e_63 B^63−n. The two inputs differ by a multiple of n, so an incomplete addition formula fails. A safe serial alternative defers window 1 (whose order digit is −27) to the root. A safe schedule is therefore a genuine mathematical constraint.

## 5. Query-specific composition and batch affine evaluation

A full Jacobian point is not needed at the final stage: only affine x is queried. For P_i=(X_i,Y_i,Z_i), let U_1=X_1Z_2², U_2=X_2Z_1², S_1=Y_1Z_2³, S_2=Y_2Z_1³, H=U_2−U_1, R=S_2−S_1. Then, under the certified preconditions,

$$x(P_1+P_2)=\frac{R^2-H^2(U_1+U_2)}{H^2 Z_1^2 Z_2^2}.$$

The experiment implements this formula and compares it with independent public-key derivation using `cryptography`. The root condition avoids division by zero and there is no need to compute Y_3.

For an affine tree, the addition denominator is u−x for points (x,y),(u,v); all are nonzero. For q denominators a_i, form prefix products, invert their final product once, and work backwards to reconstruct each a_i^{-1}. The cost is 1 inversion and 3(q−1) multiplications. In detail, q−1 multiplications build the prefixes and 2(q−1) multiplications recover individual inverses and update the reverse accumulator. Ordinary affine addition then costs two multiplications and one squaring besides the inverse; the final x-only addition costs one multiplication and one squaring.

The 30/34 split evaluated by adjacent-pair reduction, carrying any unpaired item to the next level, gives the per-signature addition counts

```
level         1   2   3   4   5   6   7
additions    32  15   8   4   2   1   1
```

For b independent signatures, multiply each count by b. Share one inversion across all denominators on each level: seven inversions total, 63b additions. Nonexceptionality is input-independent, so no zero-denominator repair is needed inside this schedule (separate fault and implementation concerns remain).

### Arithmetic cost model

Let M, S, I denote a field multiplication, squaring, and inversion respectively. Count these as abstract operations, excluding additions, negations, constant-time selection, memory access, scalar arithmetic, and control. Use representative EFD Jacobian counts (4M+2S for two affine inputs, 7M+4S for mixed addition). This is **not** an exact model of the patched assembly's instruction sequence.

- Serial Jacobian: first addition 4M+2S, remaining 62 additions 7M+4S, affine x conversion 1M+1S+1I. Total 439M+251S+1I. A safe serial order is assumed.
- Two Jacobian accumulators: two initial affine-pair additions, 60 mixed additions, then 10M+4S+1I for the derived x-only root. Total 438M+248S+1I. Root partition must be safe.
- Batched affine tree: 3(63b−7) multiplications for batch inversion across levels, 125b multiplications for 62 ordinary additions and one x-only addition per signature, 63b squarings, seven inversions. Amortized per signature: (314−21/b)M+63S+(7/b)I.

| Method | M per signature | S | I |
|---|---:|---:|---:|
| Serial Jacobian | 439 | 251 | 1 |
| Two Jacobian accumulators | 438 | 248 | 1 |
| Affine tree, b=1 | 293 | 63 | 7 |
| Affine tree, b=2 | 303.5 | 63 | 3.5 |
| Affine tree, b=4 | 308.75 | 63 | 1.75 |
| Affine tree, b=7 | 311 | 63 | 1 |
| Affine tree, b=8 | 311.375 | 63 | 0.875 |
| Affine tree, b=16 | 312.6875 | 63 | 0.4375 |
| Affine tree, b=32 | 313.34375 | 63 | 0.21875 |

At b≥7, the affine model weakly dominates the serial Jacobian count in all three dimensions; at b≥8, it strictly improves each count. At b=8, multiplication count falls by 29.1%, squaring count by 74.9%, field inversion count by 12.5%. These percentages are not latency or throughput predictions. Note that the earlier conversation incorrectly said strict improvement begins at b=7; equality holds for inversion at b=7.

For one signature, batch affine may or may not win, depending on the inversion cost and scheduling; it uses six more inversions. A hybrid tree can keep some internal nodes projective, choose small subtrees for parallel instruction issue and avoid inversion at intermediate levels. For bulk signing, scalar inversions modulo n can independently be batched (not across the field-prime inversion pool). A production batch interface would also have to manage request arrival, isolation, nonce and retry semantics and latency tails.

## 6. Restricted lower bound on table rows

Consider a model of independent signed tables with no runtime doubling or reuse of table rows, one signed nonzero selection from each table. Let T_i be stored point counts. Since signed selections are symmetric, covering each nonzero x-coordinate class requires covering all n−1 nonzero scalars in this model (at least one sign of a representative implies its opposite also available). The counting necessity is

$$\prod_i(2T_i)\ge n-1,\qquad \sum_i T_i\le2080.$$

For fixed number of tables, the product is maximized by equalizing integer sizes: replacing x,y with x+1,y−1 increases the product if y−x≥2. At 63 tables the maximum is 66^62·68, below n−1. Smaller row counts cannot help: splitting a table of size ≥2 into two positive sizes never decreases the product of signed sizes (2·2(T−1)≥2T); with the 2080-entry budget such splits extend any smaller schedule to 63 tables. At 64 tables the explicit 32-points-per-row recoding realizes coverage within budget, so 64 is optimal **within the model**. The exact inequality is checked in `certificate.json`. Zero selections, alternative decompositions, shared tables, variable-base methods, mixed doubling schedules, cache layout and compressed points fall outside this lower bound. The Booth baseline includes zero selections; the bound does not assert optimality against every Booth-like scheme.

## 7. Inversion bounds: prior art and next questions

The reported patch schedules 1140 standard divsteps per inversion. Wuille's [safegcd-bounds](https://github.com/sipa/safegcd-bounds) reports a computationally verified upper bound for half-delta divsteps for M up to 2^4096, with M≥2301079 and initial 0≤g≤f≤M (odd f for the integer gcd algorithm):

$$N_{\rm hd}\le\left\lfloor\frac{3787\log_2 M+2166}{1644}\right\rfloor.$$

Taking M=2^384 gives 885. Padding to 60-step batches yields 900 steps, 15 batches, or 21.05% fewer scheduled steps than 1140. Wuille's standard recurrence bound in this range evaluates to 1087, requiring 19 batches even if this tighter standard bound is used. His half-delta recurrence is the ordinary divstep with initial delta 1/2, equivalently doubling delta and using updates 2−delta or 2+delta with initial integer delta 1. This matches the two sampled variants in the experiment.

| Modulus | Samples per recurrence | Standard mean | Standard max | Half-delta mean | Half-delta max |
|---|---:|---:|---:|---:|---:|
| p | 2387 | 791.47 | 829 | 773.70 | 790 |
| n | 2387 | 793.21 | 828 | 774.24 | 788 |

The input set includes powers of two, boundary values and pseudorandom inputs. The maxima are not universal bounds. The script checks gcd termination and final gcd, not a modular inverse coefficient implementation. The generic formula evaluated in the original experiment also gives 885; the directly verified finite-range source bound above is sufficient. We did not rerun Wuille's hull proof. Before changing iteration counts, check which recurrence the actual patch uses, matrix coefficient size bounds for 60-step blocks, signed overflow, modular correction, final sign/scaling, and constant-time scheduling. No percent signing improvement follows directly from the reduction in divsteps.

A potential new question: use the fixed modulus rather than the entire initial triangle in (f,g) space, and retain congruence classes or lattice information in a sound reachable-state enclosure. Can one certify termination within 840 steps (14 blocks) for both p and n? This is open; sampled maxima make it conceivable but do not supply a proof. Sound refinements must retain all possible parity branches and be verified independently.

## 8. Other cheap structural checks

The isogeny-class idea can be screened cheaply. The Frobenius trace is t=p+1−n; for odd primes ℓ≠p,n, a rational cyclic ℓ-isogeny requires an invariant line on E[ℓ], equivalently a split Frobenius characteristic polynomial over F_ℓ. The discriminant t²−4p is a square modulo ℓ precisely in that case (including zero). Exact computations: no for ℓ=3,5,7,11,13,17,23,29; yes for 19 and 31. The group has odd prime order, so no rational 2-torsion; no curve in its F_p-isogeny class has rational 2-torsion either. Standard Montgomery and twisted Edwards forms require rational 2-torsion. This screens out several tempting small-isogeny/model changes; it does not rule out all efficient representations or all endomorphism techniques.

For field arithmetic, p=b^12−b^4−b^3+b−1 with b=2^32 gives a sparse linear folding relation b^12≡b^4+b^3−b+1. The patch already exploits the same sparse prime structure in Montgomery steps. A meaningful new search would optimize shared linear subexpressions, limb bounds, delayed normalization, and register-pressure/carry scheduling across multiple field operations, rather than claim this relation itself is new. Any candidate requires separate modular congruence and machine-integer range certificates.

## 9. Ergodis research agenda

The main theorem is a concrete cheap witness for unreachability. It separates admissibility from search: once the order certificate is checked, any proper subtree is admissible, and safe roots can be recognized by a highest-negative-digit test. This reduces an otherwise global curve arithmetic condition to a tiny interface invariant.

Proposed stages (not implemented in Ergodis):

1. **General certificate compiler.** Parameterize group order, radix, digit alphabet and length; compute the multiple-of-order support language via carry states. Characterize safe cuts and produce a proof certificate or explicit counterexample. Explore cases with multiple full-support representations and proper-support forbidden patterns, not only P-384.
2. **Cost-frontier search.** Label subtrees by representation (affine/Jacobian or other coordinate system), input range, nonexceptionality preconditions, live output coordinates, register use, cache footprint and depth. Optimize composition over a Pareto frontier rather than minimizing each kernel independently. Consider a root that returns only x.
3. **Certified field-block synthesis.** Discover exact arithmetic rewrites and shared reduction schedules, discharge congruence, overflow and preconditions, and lower into architecture-specific code. Compare with CryptOpt and existing formula databases rather than assuming novelty.
4. **Inversion-bound refinement.** Reproduce the published generic convex hull, then assess modulus-specific constraints; require an independently replayable certificate before reducing fixed iteration counts.
5. **Empirical acceptance.** Obtain the exact BoringSSL patch revision, inspect existing incomplete-kernel and inversion choices, build fixed-base and ECDSA microbenchmarks, and compare baseline vs. each modification separately. Measure wall time, cycles, field operations, cache misses, instruction throughput and tail latency across batches. Run functional tests, edge cases, constant-time leakage analysis and code review before deployment consideration.

The research goal is not merely a faster implementation of this curve: it is a reusable way to discover schedules that make expensive exceptional cases mathematically impossible, and to translate certified mathematical structure into improved execution.

## 10. Reproduction and evidence boundaries

Both scripts were rerun when creating the packet; see [experiment log](results/experiment.txt) and [certificate](results/certificate.json). The original script's 10,386 scalar recoding/tree checks combine deterministic boundary cases with pseudorandom nonces. The 898 coordinate comparisons use an independent `cryptography` implementation of P-384 public-key derivation. Six batch-size tests (1,2,4,8,16,32) compare 63 additional coordinates. The finite integer proofs are logically separate from these tests; passing randomized cases is corroboration, not proof. The new standard-library checker independently computes the order certificate by a forward-prefix recurrence and verifies key constants and bounds.

**Unresolved:** exact new assembly not inspected; no assembly kernels, production integration, full signature-level tests, constant-time implementation, cycle counts, formal mechanization, or exhaustive novelty review. The packet is an exploratory research artifact. It distinguishes new derivations, finite certificates, existing mathematical techniques and performance hypotheses. All external references and the supplied benchmark context are listed in [REFERENCES.md](REFERENCES.md).
