# C1377 depth-1 test of the `t = -u^2` obstruction

Date: 2026-12-06. Input: notes/C1377/redteam.md (claim 3, cofinite route). Bundle:
notes/C1377/depth1/. Notation of papers/sym5-griffiths-density (read-only): marking `s`,
`t = s^2`, root model `R_t`, `J_3(t) = j(R_t)`, forward map `f` on residues, cycle
`Z(w)`, certificate `(p, w)` as in Definition def:certificate at commit 64bfec4b2.

## Verdicts

| # | Finding                                                                                              | Label                                   |
|---|------------------------------------------------------------------------------------------------------|-----------------------------------------|
| A | The definition no longer forces `p = 3 mod 4`; `p = 5 mod 12` is allowed by condition (T)            | proved (reading of the definition)      |
| B | `(53, -1)` is a certificate, `53 = 5 mod 12`; so `t = -u^2` is not an avoiding family at depth 0     | computed; (4) rests on the appendix read at 53, see B |
| C | The square class of the parameter is constant along the tower: `t_k = t` times a square, every `k`   | proved                                  |
| D | Hence depth does not move the marking condition: `-u^2` is never rescued at `p = 3 mod 4`            | proved                                  |
| E | `t = -3u^2` avoids every certificate, at every prime, every depth, every `t'` over the same `j`      | proved                                  |
| F | On the `j`-line: no certificate reaches a curve with `j - 1728` in `-3 Q^{x2}` (genus-0 family)      | proved                                  |
| G | No genus-0 or genus-1 family comes from the sibling sign (covers of genus 3 and 5)                   | proved, with Riemann–Hurwitz by PARI    |
| H | Maximal subgroups of the linear 7-part: genus 1 (`X_0(21)`, rank 0) and genus 2                      | computed; rank 0 imported, not rechecked |
| I | The surrogate "`a` odd or `p = 3 mod 4`" for (T) has a genus-0 avoiding family                       | conjectured with evidence               |

Bottom line. The obstruction named by the red team dissolves, and a different one replaces
it and does not dissolve: the cofinite statement is false for the certificate method as it
is defined, because of E and F. The exceptional set of the method contains the infinite
family `j = 1728 - 3v^2`.

## A. The current certificate conditions

Definition def:certificate (certificates.tex) asks for `p >= 5`, `p != 7`, `p = 2 mod 3`,
and condition (T) of machinery.tex: `3 | a`, `a != 0`, and no elliptic curve over `F_p`
with trace `a` has `j = 1728`. The last clause holds when `p = 3 mod 4` or when `a` is odd,
and for `p = 1 mod 4` it excludes only the four traces `+-2x, +-2y` with `p = x^2 + y^2`.
So `p = 5 mod 12` is admitted. For `p = 1 mod 4`, `-u^2` is a square, so the reason the red
team gave for `t = -u^2` avoiding every certificate is gone, provided certificates exist at
such primes.

Two elementary facts used below (scan.py checks both at every prime of its range):
the discriminant of `R_t` is `2^12 3^12 (t-5)^6 t (t+27)^2`, so `t` is a square exactly
when Frobenius is an even permutation of `R_t[2]`; in particular odd `a` implies `t` square.

## B. A certificate at 53 for `t = -1`

`53 = 5 mod 12`, `w = 52 = -1`, markings `s = 23, 30`.

| Condition                 | Fact at `(53, 52)`                                                                 | Source                         |
|---------------------------|------------------------------------------------------------------------------------|--------------------------------|
| (1)                       | `53 = 2 mod 3`                                                                     |                                |
| (2) scalars               | `w(w+27)(w-5) != 0`, `w` a square, `s != 1`, `s^2 != -3`, `theta`, `mu`, cubic in `theta` nonzero | scan.json `exhibit_53`  |
| (2) smooth cubic          | `check_smooth` of the Selmer package passes at both markings                       | run inside marked.py           |
| (2) `Phi_s`               | separable, nonzero constant term, both markings                                    | n-53-52.json `conditions`      |
| (2) incidence open        | not certified separately; the recipe is evaluated on the fixed lines               | gap, see trust boundary        |
| (3)                       | `a = -9`, `#R = 63`; traces with `j = 1728` are `+-4, +-14`                        | scan.json                      |
| (4)                       | `N_s = 1` at both markings; system of 300 equations consistent; cup value nonzero for every `gamma^2` | n-53-52.json         |
| (5)                       | cycle `52 -> 4 -> 38 -> 11 -> 29`, predecessor 29, siblings `31 +- 4 sqrt 2`, counts 2785 = `p^2+1+(a^2-2p)` | scan.json, direct count over `F_{53^2}` |

Condition (4) is computed by the finite procedure of the paper's appendix "The certificate
at 23": star logs of the class sums on the fixed lines of `hF` (here by the Selmer
package's `k1_marked_sums.py`, with only the pencil parameter replaced), then the linear
algebra over `F_7` of `detector-23/detector_la.py` with `p mod 7 = 4`. Controls: the same
wrapper reproduces the published row at 23 byte for byte, and compute_n.py returns
`N_3 = N_{-3} = 5` there, the value of Proposition prop:cert-computation. At 53 the Frobenius
eigenvalues on `R[7]` are `1` and `4 = p`, the same shape as at 23 (`1` and `2`), and
`p != 1 mod 7`. What is not done: the appendix's lemmas are written for 23; I did not
recheck each of them with 53 in place of 23. That, and the incidence open, are the only
gaps between "computed" and "proved" for B.

The other three scalar-good residues on the same cycle also pass: `N = 5, 4, 2` at
`w = 15, 16, 29` (n-53-15.json, n-53-16.json, n-53-29.json).

Consequences. By Theorem thm:certificate, every rational `t`, integral at 53, with residue
in `{52, 4, 38, 11, 29}` and `R_t` without complex multiplication, has infinite-dimensional
summand; this includes `t = -u^2` for the ten classes `u = +-1, +-7, +-11, +-17, +-25 mod 53`,
and `t = -1` itself. In the language of claim 3: the subgroup cut out by `t = -u^2` meets
the certificate classes, so it is not avoiding. Each individual member still needs its own
prime; that is the thin-set statement, not a family obstruction.

Cheap certificates (all conditions except the geometric part of (2) and the nonvanishing
(4), with `7 | #R_w` required) for `p <= 600`: 264 at primes `5 mod 12`, 274 at primes
`11 mod 12`. For `t = -u^2`, `u = 1..40`, every member has one, always at `p = 1 mod 4`
(scan.json, `families_t=c*u^2`).

## C, D. The depth-k cover, and the marking does not move

Depth-k condition. Let `Y_k` be the curve of paths `(t_0, ..., t_k)`, `t_{j+1}` a root of
`g_{t_j}`; it is `X_0(3^{k+1})`, of genus 0, 1, 4 for `k = 1, 2, 3`, with two maps to the
`t`-line, `pi_0 = t_0` and `pi_k = t_k`. Let `Cov_0` be the depth-0 cover of the red team
(torsor, 3-torsion, `sqrt t`, sibling sign at the predecessor). A closed point `(p, t)`
carries a depth-k certificate when Frobenius fixes a point `y` of the fibre of `pi_0` on
`Y_k` (exactly one, under (T)), and its class in the fibre of `pi_k^* Cov_0` at `y` lies in
the depth-0 certificate set; the sibling datum is read at the step `(t_{k-1}, t_k)`. The
depth-k cover is the Galois closure of `pi_k^* Cov_0 -> Y_k -> P^1_{t_0}`. Because cycles
are purely periodic, "some residue on the forward cycle is a certificate" is the union over
`k` below the period.

Proposition (proved). On `Y_1`, with the Hauptmodul `h` of `X_0(9)`,
`x = h^3/(h^2+9h+27)`, `y = h(h^2+9h+27)`, one has `J_3(x) = J_1(y)`, `y != 729/x`, and
`x y = h^4`. More generally, whenever `J_1(y) = J_3(x) != 1728`,
`x y = (y^2 (x^2+18x-27)/(y^2-486y-19683))^2`. So `t_k / t_0` is a square in the function
field of `Y_k`, and for residues `chi(f(x)) = chi(x)` on `T_p`.

Proof: the two identities `J_3(x) - 1728 = (x^2+18x-27)^2/x` and
`J_1(y) - 1728 = (y^2-486y-19683)^2/y^3`. Intrinsically: `t` is the discriminant of the
curve up to squares, the discriminant class is `j - 1728`, and curves related by isogenies
of odd degree and quadratic twists have isomorphic 2-torsion. Checked: the identities at
rational points (scan.json `identities`), and `chi(f(x)) = chi(x)` at all 15758 steps of
`f` for the 57 primes `p = 2 mod 3`, `5 <= p <= 600`, with no violation.

So the marking character of the depth-k cover is the pullback of the one at depth 0, for
every `k` (this settles `k = 1` and `k = 2` and all others at once). The family `-u^2` is
not rescued by depth at primes `3 mod 4`; after A and B it does not need to be.

## E, F. The obstruction that persists: discriminant class `-3`

Theorem (proved). Let `K` be a number field, `v` a place with `K_v = Q_p`, `t` in `K` a
`v`-integral parameter with residue on the cycle of a certificate `(p, w)`. Then
`j(R_t) - 1728` is a square in `Q_p`. In particular no curve whose `j`-invariant satisfies
`j - 1728` in `-3 Q^{x2}` is reached by Theorem thm:certificate, through any parameter
over `j`, in any field, at any prime, at any depth.

Proof. `w` is a square by condition (2), the residues on `Z(w)` share its square class by
the proposition, and `J_3(t) - 1728 = (t^2+18t-27)^2/t`, so `j - 1728` is a unit square at
`v`. If `j - 1728 = -3 r^2` with `r` rational, then `-3` is a square modulo `p`, so
`p = 1 mod 3`, against condition (1).

- On the `t`-line this is the genus-0 family `t = -3u^2`. scan.json: for `u = 1..40` and
  all 57 primes, `t` is never a square and no member has a cheap certificate at any depth
  (0 of the pairs).
- On the `j`-line it is `j = 1728 - 3v^2`, a genus-0 family of rational `j`; these are the
  curves with `Q(sqrt -3)` inside `Q(E[2])`, that is, discriminant in `-3 Q^{x2}`.
- With the old condition `p = 11 mod 12` the constants `-1` and `-3` both gave such
  families; the relaxed (T) removes `-1` and leaves `-3`. No other constant does this:
  for `c` outside `{1, -3}` times squares, `c u^2` is a square at half of the primes
  `2 mod 3` (scan.json for `c = 2, 3, -2, 5`).
- Neither natural escape is available inside the paper's machinery. At `p = 1 mod 3`
  Frobenius has determinant 1 on `E[3]` and cannot have eigenvalues `1, -1`, so
  Proposition prop:tower-at-p (a unique rational path) fails. Over `Q_{p^2}` Frobenius is
  trivial on `E[3]` and all four subgroups are fixed.

## G. Sibling sign

On `Y_1` (coordinate `h`) the sign at the step `x -> y` is the quadratic character of
`D = 5J(J - J_1(5)) delta(y) delta(729/x)`, `J = J_1(y)`. sibling_cover.out: the squarefree
part of `D` has degree 8 and that of `xD` degree 11, so `z^2 = D` has genus 3 and
`z^2 = xD` genus 5 (constants only twist these curves). A rational `t` whose sign is `+1`
at every admissible prime, at depth 0, gives a point on one of these two curves over the
field of its predecessor root; when the predecessor is rational this is a rational point,
and in general it is a rational point of a curve whose genus is at least that of the double
cover (its holomorphic differentials contain those of the double cover that are odd under
the involution). So finitely many `t` by Faltings; no family. The sign factors separately
do give low genus (`x` and `J - 1728`: genus 1; these are the marking class again).

## H. Linear 7-part

covers.json, with the branch cycles of redteam.md modulo 7: the Borel subgroup gives a
cover of degree 8 and genus 1 (`X_0(21)`; rank 0 over `Q` is the standard fact about the
curve 21a, imported here and not recomputed), and both classes of `S_4` give degree 7 and
genus 2. Subgroups of the affine group that surject onto `SL_2(F_7)` meet `V` in `0` or
`V` (irreducibility) and are the torsor covers of genus at least 61612. So nothing of
genus 0 or 1 with infinitely many rational points comes from the 7-part, the eligibility
condition `7 | #R_w`, or the surrogate `a != 0 mod 7`. Scope: maximal subgroups of the
linear quotient only; mixed subgroups of the full fibre product were not enumerated.

## I. A surrogate trap in condition (T)

A finite cover cannot encode "no curve with trace `a` has `j = 1728`"; the red team's
route would use "`a` odd or `p = 3 mod 4`". For `t = -u^2` with a rational point of order 2
on `R_t` this surrogate fails at every prime: `p = 3 mod 4` makes `t` a non-square, and
at `p = 1 mod 4` the trace is even. The condition "2-torsion point and `-t` a square" is a
double cover of `X_0(6)` branched at two cusps, so of genus 0 (divisor of `t` on `X_0(6)`
read off the cusp widths; not computed here). Members found by even trace at all 57
primes: `u = 5, 26/5, 27/5, 37/10, 41/15` (scan.json). True cheap certificates exist for
them, all with `a = 2 mod 4` (for example `p = 173`, `a = 6` for `u = 5`), so the family
is covered by the method but invisible to that surrogate. Candidate repair, unverified:
the traces `+-2x` are determined up to sign modulo 16 by `p` modulo 32, so
"`a != +-2x_0 mod 16`" is a Frobenius condition at 2-power level. The weaker statement
that the traces with `j = 1728` are `2, 6` or `4` modulo 8 for `p = 5 mod 8`, and `2, 6`
or `0` for `p = 1 mod 8`, is checked in scan.json.

## Mystery ledger

- Settled: whether `-u^2` persists (no: certificate at 53, subject to the gaps of B).
- Settled: whether depth moves the marking condition (no, at any depth; proposition of C).
- New and settled as an obstruction: discriminant class `-3` (E, F).
- Open: does a cycle with conjugate markings rescue class `-3`? For `w` a non-square the
  two cubics `V_s, V_{-s}` are conjugate over `F_{p^2}` and exchanged by a coordinate
  permutation outside `A_5` (Selmer paper, Lemma 2.1), so `X_w = (Z_s + Z_{-s})/2` should
  descend to `F_p`, with class computable from the fixed lines of `hF` for `h` in the
  nontrivial coset. Gate: a return lemma for conjugate markings, then one computation at a
  small prime, for example `t = -3` times a square modulo 11, 17 or 23.
- Open: why `N_s` varies along one cycle at 53 (`1, 5, 4, 2`) while the appendix has `5`
  at 23; nothing is claimed from the values beyond nonvanishing.
- Open: the image at 2-power level for the family of I.
- Carried over from redteam.md: residues at the cusps; relations among the four classes
  over one `j`.

## Computation bundle (notes/C1377/depth1/)

Replay, from the repository root: `bash notes/C1377/depth1/replay.sh`; with
`GP=<gp 2.17>` and `SAGE=<sage 10.9>` for the optional routes (both from nixpkgs). All
routes were replayed on 2026-12-06.

| File               | Role                                                                                             |
|--------------------|--------------------------------------------------------------------------------------------------|
| scan.py, scan.json | identities; square class along `f`; cheap certificates for `5 <= p <= 600`; exhibit at 53 with direct sibling counts; families `c u^2`, `u = 1..40`; traces with `j = 1728` modulo 8; even-trace members |
| marked.py          | wrapper around the Selmer package's `k1_marked_sums.py`, parameter replaced                       |
| marked-sums/       | star logs at 53 for `w = 52, 15, 16, 29`, both markings each                                     |
| compute_n.py       | `N_s` and the cup value from star logs, using `detector-23` of the density paper unmodified      |
| n-53-*.json        | its outputs                                                                                      |
| sibling_cover.gp, .out | squarefree parts of `D` and `xD` on `X_0(9)`, genera                                          |
| covers.py, covers.json | cycle types and genera for the maximal subgroups of `PSL_2(F_7)`                              |
| INPUTS.sha256      | hashes of the read-only package files the Sage route depends on                                  |
| SHA256SUMS         | hashes of the bundle; replay.sh checks both manifests first                                      |

Tool choice. Ergodis was not used: the work is point counts over prime fields, a
factorization over `Q(h)`, and a rerun of the two papers' own Sage and NumPy pipelines so
that the result at 53 is comparable with the published row at 23; the one group action
(cosets of `PSL_2(F_7)`, at most 8 points) is below the scale where the orbit kernel
matters. This is a deviation from the Ergodis-first rule and is recorded as such.

Trust boundary. Certified by computation: everything in scan.json and covers.json (Python
integers), the PARI factorization, the star logs (Sage, with the package's own chord
recomputation switched on), and the linear algebra over `F_7`. Proved in the text: A, C,
D, E, F, and the reduction in G. Not certified: the transfer of the appendix's lemmas from
23 to 53; nonemptiness of the incidence open at 53; the genus of the family in I; rank 0
of `X_0(21)`. Independent cross-checks: the sibling condition at 53 by closed form and by
direct count; the wrapper against the published row at 23; `N = 5` at 23. Negative
statements are bounded: "no cheap certificate for `-3u^2`" is for `u = 1..40`,
`5 <= p <= 600`, all depths, and is implied by the theorem of E; "no violation" of the
square class is for the same primes.

## Recommended next step for the cofinite route

Restate the target as "all but finitely many rational `j` outside `1728 - 3 Q^2`", or
first extend the certificate to conjugate markings (ledger, first open item) and test it
at one small prime; the second is the higher-value move, since without it the method
cannot reach an explicit infinite family of curves. Independently, replace the (T)
surrogate by a 2-power-level condition before any subgroup enumeration.
