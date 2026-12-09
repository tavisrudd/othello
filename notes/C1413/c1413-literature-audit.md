# C1413 literature audit: exception-free fixed-base P-384 trees

Date: 2026-12-09. Lane: `gem-mining`. Conventions: `notes/literature-audit-conventions.md`.
Subject: the claims of `notes/C1413/packet/zip/p384-research-packet/RESEARCH.md` (read as data).

## 1. Opening summary

**1 of 21 named sources was read at full text** (Agievich, IACR ePrint 2026/1881, first version).
Seven were read partially, five are characterised only through a secondary source, and eight are
at abstract/metadata depth (see the table in section 2).

| Claim | Verdict |
|-------|---------|
| C1: digit set + "no exception at any non-root addition" | **Partially pre-empted.** The serial (left-to-right, incl. the doubling-free fixed-base variant) form, for exactly the digit set D={±1,±3,…,±(B−1)}, is Agievich 2026 Theorem 1 with Example 2: "an exception can occur only at the final addition". Agievich attributes similar results to Bos–Costello–Longa–Naehrig ePrint 2014/130 Prop. 1 and to Agievich–Poruchnik–Semenov 2022. The recoding itself is Okeya–Takagi (via Agievich Example 2) and is the radix-B version of Hamburg's signed all-bits-set transform. **What survives:** the claim for *every proper subtree of every binary addition tree*. That needs subset sums with gaps, which Agievich's magnitude argument does not handle. The packet gets it from the order's unique full-support representation (the finite certificate). No predecessor for this was located within the stated coverage. |
| C2: root-partition iff theorem, 621,795,050 safe partitions, min depth 7 | **Partially pre-empted, for one split only.** Agievich 2026 Theorem 2 gives a *sufficient* condition for the serial final addition to be safe: d odd, d<q, and q mod B = q mod 2B. Auditor's inference, checked numerically: condition (g) holds iff e_0<0. So Theorem 2 is the packet's criterion for the single split {0}|{1..63}, given only as sufficient. For P-384, n mod 64 = 51 and n mod 128 = 115, so (g) fails, which is consistent with the packet's failing serial nonce. **What survives:** the iff over all 2^63−1 unordered root partitions, the highest-negative-digit test, the count, and the depth-7 optimum. No predecessor was located within coverage. |
| C3: 64 windows optimal under a 2,080-entry signed-table budget | **No predecessor located within the stated coverage.** No targeted search was run for this counting bound. It is a short product-maximisation argument inside a restricted model. |
| C4: level-wise batched affine tree, (314−21/b)M+63S | **Technique already credited** (Montgomery batch inversion; the packet's REFERENCES item 9). The operation count is the packet's own arithmetic. No search was run for batched-affine fixed-base trees. |
| C5: half-delta divstep bound 885 | **Already credited** by the packet (Wuille safegcd-bounds). Not re-audited. |

**Pre-emption found:** Agievich 2026 (section 5). The triage expectation that serial
exception-freeness is folklore was too weak. For this digit set it is a stated, proved theorem with
a fixed-base corollary, and the serial root condition has a published sufficient criterion.

## 2. Sources

Read-depth vocabulary as in the conventions. The "Rel." column says which claims each source bears
on. All bibliographic fields come from the metadata cited in the "Access" column.

| # | Citation (from consulted metadata) | Identifier | Read depth | Access | Sections relied on | Rel. |
|---|------------------------------------|------------|------------|--------|--------------------|------|
| 1 | S. Agievich, "Constant-Time Conditions for Left-to-Right Scalar Multiplication", IACR ePrint (received 2026-09-03, revised 2026-10-11) | ePrint 2026/1881 (no DOI) | **full text** (first version: abstract names three Comb variants; the revised abstract names two) | Wayback `20261002082556id_/https://eprint.iacr.org/2026/1881.pdf`, sha256 `f4112bbc0d44f3de0a01ef8f420d2e4f8340a2df883182027fb697e67d2d9aa6`. Direct ePrint fetch was a Cloudflare 403. Revision history from the ePrint abstract page via WebFetch | §1 setting, Thm 1, Thm 2, Examples 1–2, fixed-base remark; §2 Comb; §3 both proofs; refs | C1, C2 |
| 2 | J. W. Bos, C. Costello, P. Longa, M. Naehrig, "Selecting Elliptic Curves for Cryptography: An Efficiency and Security Analysis" (J. Cryptogr. Eng. 6 (2016) 259–286, per Agievich ref. [2]) | ePrint 2014/130 | partial (ePrint version from the Wayback snapshot; published version not read) | Wayback `20260903170254id_/https://eprint.iacr.org/2014/130.pdf`, sha256 `a5e06d9328cd1d91c62b21073360eefacf717b00f3893e15397f4effc5ae3bdb`. Not cached: published DOI not confirmed from metadata | §4 fixed-window steps, Proposition 1 statement, "fixed-base scenario" paragraph | C1, C2 |
| 3 | J. Renes, C. Costello, L. Batina, "Complete Addition Formulas for Prime Order Elliptic Curves", LNCS, EUROCRYPT 2016, pp. 403–428 (Crossref) | DOI 10.1007/978-3-662-49890-3_16; OpenAlex W2400247270 | partial (author copy hosted by MSR; published LNCS version not read) | cache key `10.1007/978-3-662-49890-3_16`, sha256 `c1e1f1fda2f0f588cbcc35bd99f0de06a3d33be5ac3d3e4e10d9188da03f1271` | §1 intro ("Side-channel protection" paragraph); keyword grep of the rest | C1 (context) |
| 4 | M. Hamburg, "Fast and compact elliptic-curve cryptography" | ePrint 2012/309 (no DOI) | partial (author-site copy; ePrint version not compared) | https://www.shiftleft.org/papers/fff/fff.pdf, sha256 `754c7abf11dc12ea4d4919c6290121f64916b2680c180e173cb03cb34590eb95`. ePrint fetch was a Cloudflare interstitial | Intro; §2.2 (works in the q-torsion of a twisted Edwards curve); signed multi-comb section | C1 (recoding) |
| 5 | Halo2 book, "Fixed-base scalar multiplication" | URL in the brief | partial | fetched 2026-12-09, sha256 `7685aa7d3d21be5605e1f08e3d915ebf6b2fea34e5346a97bdbd9c1774ac8afb` | window table, (k+2) offset note, algorithm steps, complete-last-window note | C1, C2 |
| 6 | Halo2 book, "Addition" (`…/ecc/addition.html`) | URL | partial | sha256 `f5a3674e4fcddbbcaa149c58cf68521e1603aa345c992a1f3f2d1c738a73096f` | "Incomplete addition" section only | C1 |
| 7 | Halo2 book, "Variable-base scalar multiplication" (`…/ecc/var-base-scalar-mul.html`) | URL | partial | sha256 `7f85310a2ccecc476f6294763e773156767b4af9a2003239e63a9ed08122cfba` | keyword grep: exceptional-case paragraph (accumulator-bound argument; last c iterations complete) | C1 |
| 8 | bitcoin-core/secp256k1 `src/ecmult_gen_impl.h` and `src/group.h` (master; latest commit touching ecmult_gen_impl.h is 81a5a756, 2026-08-16, per the GitHub API) | URL | partial | raw.githubusercontent.com master, ecmult_gen_impl.h sha256 `c03ba593db67e430f000d7d7b0305be9c020cdb91a407b9dc4dfbe40ce674332`; group.h not saved | ecmult_gen comment block (lines ~33–180), add calls (~264–335); `gej_add_ge` contract in group.h | C1 |
| 9 | K. Okeya, T. Takagi, "The Width-w NAF Method Provides Small Memory and Fast Elliptic Scalar Multiplications Secure Against Side Channel Attacks", LNCS, CT-RSA 2003, pp. 328–343 (Crossref; Agievich ref. [11] gives 328–342) | DOI 10.1007/3-540-36563-x_23; OpenAlex W2134899616 | secondary only (Agievich 2026, full text, Example 2: D={±1,…,±(B−1)}, odd scalars, h=1+⌊log_B q⌋) | Springer PDF blocked (HTML returned); no OA location in OpenAlex | — | C1 (recoding) |
| 10 | M. Joye, M. Tunstall, "Exponent Recoding and Regular Exponentiation Algorithms", LNCS, AFRICACRYPT 2009, pp. 334–349 (Crossref) | DOI 10.1007/978-3-642-02384-2_21; OpenAlex W1507823573 | abstract/metadata only (Crossref + OpenAlex records) | Springer PDF blocked; no OA location in OpenAlex | — | C1 (recoding) |
| 11 | T. Izu, T. Takagi, "Exceptional Procedure Attack on Elliptic Curve Cryptosystems", LNCS, PKC 2003, pp. 224–239 (Crossref) | DOI 10.1007/3-540-36288-6_17; OpenAlex W1483700347 | abstract/metadata only (Crossref, OpenAlex, Semantic Scholar records) | Springer PDF blocked; no OA location | — | C1 (motivation) |
| 12 | J. Bos, M. Coster, "Addition Chain Heuristics", LNCS, *Advances in Cryptology — CRYPTO '89 Proceedings*, pp. 400–407 (Crossref). The brief's "EUROCRYPT 1989" does not match this metadata | DOI 10.1007/0-387-34805-0_37; OpenAlex W1570820619 | abstract/metadata only (Crossref record) | Springer PDF blocked | — | none located (C2 schedules are trees, not chains) |
| 13 | S. Agievich, S. Poruchnik, V. Semenov, "Small scalar multiplication on Weierstrass curves using division polynomials", Mat. Vopr. Kriptogr. 13(2) (2022) 17–35 (per Agievich ref. [1]) | — | secondary only (Agievich 2026, full text, Example 2: "Similar results are established in [2, Proposition 1] and [1]") | not fetched | — | C1 |
| 14 | R. Susella, S. Montrasio, "A Compact and Exception-Free Ladder for All Short Weierstrass Elliptic Curves", LNCS (2017 per OpenAlex) | DOI 10.1007/978-3-319-54669-8_10 | abstract/metadata only (OpenAlex record; no abstract present) | promoted screen hit | title only: ladder (variable-base) | none located |
| 15 | Y. Jin, A. Miyaji, K. Tanaka, "Efficient FPGA Design of Exception-Free Generic Elliptic Curve Cryptosystems", LNCS (2021) | DOI 10.1007/978-3-030-78372-3_15 | abstract/metadata only (OpenAlex record; no abstract present) | promoted screen hit | title only | none located |
| 16 | M. A. Aardal, D. F. Aranha, "2DT-GLS: Faster and Exception-Free Scalar Multiplication in the GLS254 Binary Curve", LNCS (2024) | DOI 10.1007/978-3-031-58411-4_3 | abstract/metadata only (OpenAlex record; no abstract present) | promoted screen hit | title only: binary GLS curve | none located |
| 17 | H. Hışıl, N. F. Pala, "LadderPrime: Exception-Free, Twist-Insensitive, and Constant-Time Ladder for Prime-Order Elliptic Curves", Int. J. Inf. Secur. Sci. (2026) | DOI 10.55859/ijiss.1867564 | abstract/metadata only (OpenAlex abstract) | promoted screen hit | abstract: Kummer-line ladder with complete behaviour | none located |
| 18 | P. Wuille, safegcd-bounds | GitHub URL (packet ref. 6) | secondary only (packet RESEARCH.md §7, itself unverified) | not fetched | — | C5 (already credited) |
| 19 | M. Hedabou, P. Pinel, L. Bénéteau, "Countermeasures for preventing Comb method against SCA attacks", ISPEC 2005, LNCS 3439, pp. 85–96 (per Agievich ref. [7]) | — | secondary only (Agievich §2: origin of SAB-Set) | not fetched | — | C1 (recoding lineage) |
| 20 | A. Russon, "Exploiting dummy codes in elliptic curve cryptography implementations", SSTIC 2020, pp. 229–249 (per Agievich ref. [13]) | — | secondary only (Agievich §2: proves the LSB-Set "final-addition-only" result under h ≥ 2w+5) | not fetched | — | C1 |
| 21 | Halo2 Sinsemilla argument, linked from source 6 | — | abstract/metadata only (link text seen in source 6; page not fetched) | not fetched | — | C1 |

What each read source establishes. Every relation statement here is the auditor's own inference
unless it is quoted.

- **Agievich 2026 (1).** Theorem 1 covers the serial left-to-right loop with q odd, 0∉D,
  M<q(B−1)/(2B+1), and either M<mB or "D contains only odd numbers". Under these conditions, "an
  exception can occur only at the final (i = 0) addition". The exceptions covered are an O operand,
  an inverse pair, and a hidden doubling. Theorem 2 adds two conditions: d odd with d<q, and
  q mod B = q mod 2B. Then "no exceptions occur in the main loop". The fixed-base remark says
  doublings "can be eliminated entirely by precomputing a two-dimensional table P[i][j]=(j(2^b)^i)P".
  This is the packet's table. The proof is a magnitude argument on the serial prefix sums s_i. It
  treats no addition order other than the serial one, no trees, and no partition classification.
- **Bos–Costello–Longa–Naehrig (2).** Proposition 1 is variable-base and fixed-window: "no
  exceptions occur", with the final addition done by a "complete masked" addition. On fixed-base
  tables it says: "As far as we know, one cannot show (for all inputs) that a current active point
  in the fixed-base scalar multiplication will not be the same (or have an opposite sign) as one of
  the many precomputed values". They fall back to complete or masked additions. Inference: in 2014
  fixed-base exception-freeness was regarded as open, and Agievich 2026 closes it for serial schedules.
- **Renes–Costello–Batina (3).** States that proving the running value is never equal or inverse to
  table entries "can be difficult", and that fixed-base routines are "even more difficult" without
  complete formulas. Their answer is complete formulas, not a digit certificate. No pre-emption.
- **Hamburg (4).** Signed all-bits-set multi-comb: di∈{±1} via (e+2^D−1)/2 (mod q). The packet's
  a=(k'+B^W−1)/2 is the radix-B analogue (inference). The curve is twisted Edwards, so no
  exceptional-case analysis is needed. No pre-emption of C1/C2.
- **Halo2 (5–7).** Fixed-base: incomplete addition is used for all but the last window. The table
  offset is (k+2), because (k+1) yields equal points for k0=7, k1=0. Complete addition is used in
  the last window "to handle a corner case for which the last step is a doubling". Variable-base: an
  accumulator-magnitude argument, with the last c iterations made complete. Both are serial and both
  make the root complete rather than classifying safe roots. No pre-emption of the tree or partition
  claims.
- **libsecp256k1 (8).** The signed-digit comb uses the same (2^COMB_BITS−1)/2 offset recoding. The
  final offset was chosen because it "allows using (in a future improvement) an incomplete addition
  formula for most of the multiplication". The current code calls `secp256k1_gej_add_ge`, whose
  contract excludes only b = infinity. No exception-freeness proof was found in the comments read.

## 3. Citation graph

Seeds are pinned by DOI. OpenAlex IDs were obtained from `https://api.openalex.org/works/https://doi.org/<DOI>`.
Queries were run on 2026-12-09.

| Seed | OpenAlex (`cites:`) | Crossref `is-referenced-by-count` | Semantic Scholar `citationCount` |
|------|---------------------|-----------------------------------|----------------------------------|
| Renes–Costello–Batina, DOI 10.1007/978-3-662-49890-3_16, W2400247270 | 107 | 70 | 107 |
| Izu–Takagi, DOI 10.1007/3-540-36288-6_17, W1483700347 | 57 | 38 | 77 |

Verbatim queries (DOI and W-ID substituted per seed):
- `https://api.openalex.org/works?filter=cites:W2400247270&per-page=1` → `meta.count`
  (and `cites:W1483700347`)
- `https://api.crossref.org/works/10.1007/978-3-662-49890-3_16` → `message.is-referenced-by-count`
- `https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/978-3-662-49890-3_16?fields=citationCount,title`

To tell an empty result from an error, each response was checked for HTTP 200, and the count was
read from a parsed JSON field, never defaulted. Semantic Scholar's returned title was checked
against the seed. All six responses were HTTP 200 with nonzero counts.

The three services disagree. Crossref is consistently lower. For Izu–Takagi, Semantic Scholar
exceeds OpenAlex by 20 works. These are reportable indexing differences.

**Screen 1 (largest set: RCB in OpenAlex, 107; the Semantic Scholar set is the same size).** Fetched
`https://api.openalex.org/works?filter=cites:W2400247270&per-page=100&page=1` and `&page=2`. All 107
records were fetched, and the screen ran over `display_name` (title) only. A cursor request that
included `select=` returned HTTP 401 and was replaced by plain paging.
**Screen 2 (Izu–Takagi in Semantic Scholar, 77).**
`https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/3-540-36288-6_17/citations?fields=title,externalIds,year&limit=100&offset=0`.
All 77 were fetched; the screen ran over title only.
Script: `notes/C1413/scripts/c1413_citation_screen.py` (copied byte-for-byte from the audit scratch copy; as written it pages OpenAlex by cursor, while Screen 1 was run with the plain `page=` URLs quoted above after the cursor form failed, so the committed script reproduces the regex and Semantic Scholar path exactly and the OpenAlex path only approximately). Regex (Python, `re.I`):

    exception|exceptional|incomplete addition|comb|fixed-base|fixed base

Screen 1 produced four hits, rows 14–17. Screen 2 produced one hit, row 14 again. None is fixed-base
or tree-shaped by title or abstract. Agievich 2026 was **not** in either citing set as screened: it
cites Okeya–Takagi and BCLN, not RCB or Izu–Takagi. It was found by the targeted web search below.
The screens alone would have missed the pre-emption.

## 4. Coverage

Searched, and nothing found beyond what is listed above:
- Both citing-title screens (section 3).
- One targeted web search (WebSearch, standard mode): "exceptional cases fixed-base comb scalar
  multiplication incomplete addition formulas proof never occur group order digits". It surfaced
  Agievich 2026/1881 and RCB. No source located treats arbitrary addition trees or root partitions.
- Bounded keyword greps of sources 3–8.

Could not access (these license nothing; open gaps):
- Full texts of Okeya–Takagi, Joye–Tunstall, Izu–Takagi and Bos–Coster (Springer blocked; no OA
  copy found).
- Agievich–Poruchnik–Semenov 2022 (Mat. Vopr. Kriptogr.; not attempted), and Russon (SSTIC 2020).
- Agievich's revised version of 2026-10-11 (only version 1 was read; the revision dropped MSB-Set
  from the abstract).
- The published JCE version of BCLN.
- The forward-citation set of Agievich 2026 and of BCLN (not run).
- MathSciNet: **NOT COVERED**.
- Google Scholar: blocks automation, not used.
- The IACR ePrint server: Cloudflare-blocked for direct fetch; the Wayback Machine was used instead.
- No search for C3 (table lower bound) or for batched-affine fixed-base trees (C4).

Any "to our knowledge" sentence about the tree-wide and partition results must stay hedged and name
Agievich 2026 and BCLN Prop. 1 as the serial predecessors.

## 5. Exact pre-emption and surviving result

Agievich 2026 (ePrint 2026/1881, read at full text, version 1) proves the following for exactly the
packet's alphabet D={±1,±3,…,±(B−1)} (his Example 2, attributed to Okeya–Takagi), in the serial
left-to-right loop. Every addition except the final one is exception-free whenever q is odd and
q≥2B+3; the paper later notes this size condition can be omitted. His fixed-base remark covers the
doubling-free two-dimensional table. Theorem 2 makes the final addition safe as well when d is odd,
d<q, and q mod B = q mod 2B. He cites BCLN 2014/130 Prop. 1 and Agievich–Poruchnik–Semenov 2022
for "similar results".

So the packet's serial-schedule content is pre-empted: the exception-free non-root additions, and
the need for a complete or safe final step. The packet's sentence "This conclusion is valid for
every proper subtree … not just a serial schedule" marks the boundary.

What survives, with no predecessor located within the coverage above:
- (i) Safety of every proper subtree of every binary addition tree, which needs non-contiguous
  subset sums. It is proved from the order's unique full-support D0-representation, a finite
  carry-state certificate, not from magnitude bounds.
- (ii) The necessary-and-sufficient root-partition criterion: exactly one of n_A, n_C negative, or
  equivalently a highest-negative-digit test, with an explicit failing nonce for each unsafe split.
- (iii) The P-384 count of 621,795,050 safe partitions and the depth-7 optimum.

Auditor's inference, checked by script on P-384 and on 20,000 random odd 384-bit q: Agievich's
condition (g) is equivalent to e_0<0. So his Theorem 2 is the special case of (ii) for the split
{0}|{1..63}, given there only as sufficient; (ii) shows it is also necessary for that split. The
manuscript should cite Agievich for the serial case and for the recoding lineage, and present
(i)–(iii) as the extension.

## 6. Incidental observations

- BCLN 2014/130 (ePrint, Wayback 2026-09-03), "fixed-base scenario" paragraph, called fixed-base
  table exception-freeness unprovable "as far as we know". This is useful historical framing for a
  related-work paragraph.
- The brief dates Bos–Coster to EUROCRYPT 1989. Crossref for DOI 10.1007/0-387-34805-0_37 gives
  "Advances in Cryptology — CRYPTO' 89 Proceedings".
- Okeya–Takagi page range: Crossref gives 328–343, while Agievich ref. [11] gives 328–342.
- The OpenAlex `cited_by_count` field (111 for RCB, via the DOI lookup) differs from the `cites:`
  filter count (107) on the same day.
