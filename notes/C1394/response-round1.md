# C1394 Round-1 Revision Response Log (Astra Cold Read)

This note records the item-by-item resolution of every point raised in
`notes/C1394/coldread-astra.md` in the revised manuscript
`notes/C1394/prelim/c1394-clean-cofinite.tex` and verification bundle
`notes/C1394/bundle/`.

## 1. Global cycle construction & seed transport (§2.3–2.4)

- **Undefined `e_0` / `\Sigma` / `\theta_u` replaced by explicit Schoen morphisms**:
  Replaced the rational divisor `e_0 = \frac{1}{2}(P_1+P_2)`, `\Sigma`, `\theta_u`,
  and Zhang/Beauville comparison with Schoen's explicit basepoint-free homogeneous
  morphism `\pi_t([x:y:z]) = [x^2 z : x(2y^2 + ax^2 + az^2) : z^3]` from `C_t` to
  Schoen's curve `E^{\mathrm{Sch}}_{t-2}` (`a = t - 2`), the explicit relative
  homologically trivial `1`-cycle
  `\Xi_t = (\varrho_t)_*(C_t) - [-1]^3_*(\varrho_t)_*(C_t)` (which satisfies
  `[-1]^3_* \Xi_t = -\Xi_t` identically as a cycle), and the explicit V\'elu
  degree-`2` isogeny `\eta_t : E^{\mathrm{Sch}}_{t-2} \to E_t` over
  `\Z[1/2, t, (t(t-1)(t-4))^{-1}]`. All three formulas and smoothness loci are
  symbolically verified in `c1394_checks.py`.
- **Construction & Seed-Transport Lemma (`lem:global-cycles`)**:
  Proves explicitly: (i) basepoint-freeness of `\pi_t` and cycle-level oddness of
  `\Xi_t`, (ii) explicit `2`-isogeny `\eta_t`, (iii) existence of
  `\mathcal Z_1, \mathcal Z_2` over `B_{\Z[1/6]}` and exact cycle-level
  equivariance under `\tau_1, \tau_2` and `s \mapsto -s`, (iv) explicit
  `S_3 \times \{\pm 1\}^3` idempotent projector `P` with denominator `48` (unit in
  `\Z_{17}`), projected integral Abel--Jacobi classes `b_1, b_2 \in H^1(B, T)`,
  and seed non-vanishing at `u = 49` (`a = 47`).
- **Seed comparison & no `17`-primary torsion**:
  Verified `u = 49` lifts to a closed point `P_{\mathrm{seed}} \in B(\Qbar)`
  (`u' = 49/48 \notin \{0,1,4,\infty\}`, `49s^2 + 94s + 49 = 0` avoids all
  excluded points of `U_s`). At `u = 49`, `\Xi_{49}` is literally Schoen's cycle
  `\Xi_{47}` \cite[(1.5)]{Schoen2000} and `P` induces the same `S_3 \times \{\pm 1\}^3`-isotypic
  projection on `H^3` as Schoen's projector. Justified absence of `17`-primary
  torsion in `H^1(G_\Q, T_{47})` via irreducibility and non-triviality of
  `T_{47}/17` (`H^0(G_\Q, T_{47} \otimes \Q_{17}/\Z_{17}) = 0`) and the long exact
  sequence of `0 \to T_{47} \to V_{47} \to V_{47}/T_{47} \to 0`.

## 2. Finite \'etale maps & target opens (§2.5)

- Defined `U_t = \Pone_t \setminus \{0, 1, \infty\}`,
  `U_t^\circ = \Pone_t \setminus \{0, 1, \infty, \omega, \omega^2\}`, and `U_s`
  as the exact full preimage of `U_t^\circ` under `t = s^2`. Thus `U_s \to U_t^\circ`
  is finite \'etale of degree `2`, `B \to U_s` is finite \'etale of degree `4`,
  and `B \to U_t^\circ` is finite \'etale of degree `8`.
- Removed the unverified claim that `B \to U_u` is finite; seed non-vanishing is
  established directly by specialising at `P_{\mathrm{seed}} \in B(\Qbar)` over
  `u = 49` (and verified symbolically in `c1394_checks.py`).

## 3. Cadoret specialisation (§3)

- Separated arithmetic `\Pi = \pi_1(B)` from geometric
  `\overline{\Pi} = \pi_1(B_{\Qbar})` in Lemma~\ref{lem:specialization}.
- Verified Lie-semisimplicity, `\overline{\Pi}`-Lie-perfectness (Fact 2.5.2.1),
  and absence of `\overline{\Pi}`-Lie-coinvariants (and invariant
  subobjects/quotients) for `\Lie(\overline{\Pi}_V) \cong \mathfrak{sl}_2(\Q_{17})`
  acting via irreducible `\Sym^3`.
- Cited \cite[Fact~2.5.2.1 and Thm.~2.6.1.2]{Cadoret} cleanly without
  alternating with Cor. 4.4.2.

## 4. Pro-17 Chebotarev details (§4)

- In Lemma~\ref{lem:chebotarev}, explicitly chose `1`-cocycle representatives
  `c_1, c_2` and defined the combined affine homomorphism
  `\Psi_m : G_{L'_0} \to (T/17^m \oplus T/17^m) \rtimes \Gal(M'_m/L'_0)` with
  `L_{17} = \Qbar^{\ker \Psi_m}`, making `L_{17}/L'_0` manifestly a finite Galois
  `17`-extension.
- Explicitly recorded the conjugation formula
  `\Psi_m(\tau)\cdot((17^c v, 0), I)\cdot\Psi_m(\tau)^{-1} = ((17^c Av, 0), I)`
  showing that conjugating the Frobenius lift replaces `v` by an invertible linear
  transform `Av \in T \setminus 17T`, preserving non-vanishing of the first
  component and vanishing of the second.
- Removed the unnecessary `t_0 \not\equiv 4` exclusion.

## 5. Labeled finite-field eigenline permutation & Landen map (§5)

- Gave both `x`- and `y`-coordinates of the Landen `2`-isogeny `\psi_s` in
  \eqref{eq:landen-xy} and verified both coordinates and `s \mapsto -s`
  equivariance in Lemma~\ref{lem:4torsion} and `c1394_checks.py`.
- Proved the labeled finite-field permutation lemma in full in
  Lemma~\ref{lem:permutation-return}(i) without citing Shnidman--Sweeting:
  (1) existence and uniqueness of the outgoing square root `s`,
  (2) preservation of admissibility, (3) injectivity via the two unique eigenlines
  and dual isogeny `\psi_s^\vee` tracking `(T_0, T_1)`, (4) bijectivity and
  periodicity.
- In Lemma~\ref{lem:permutation-return}(ii), explicitly allowed choosing both
  a prime `\mathfrak P_N \mid \mathfrak p_N` of `L_N` and the square roots
  `\alpha_N = \sqrt{4-t_N}`, `\beta_N = \sqrt{4-t'_N}` in `L_N` so their
  reductions match `(\alpha_0, \beta_0)`.

## 6. Amplification, cycle-level sign, factorisation through Griff^1, compositum `L_0 L_N` (§6)

- **§6.1**: Explicitly deduced from `[K_N \cdot F_{N_{q-1}} : F_{N_{q-1}}] = 2^{N-m_1} \ge 2^{N-k'}`
  that `m_1 \le k'`, so at most `k'` steps have degree `1`.
- **§6.2**: Because `\Xi_u` satisfies `[-1]^3_* \Xi_u = -\Xi_u` identically as a
  cycle, Lemma~\ref{lem:global-cycles}(iii) directly yields
  `\sigma(\kappa_N) = \epsilon \kappa'_N` at the cycle level (hence in
  `\Griff^1(E'^3_{t_0,\Qbar})\otimes\Q`).
- **§6.3**: Stated the character-free elimination accurately: earlier classes are
  fixed by `\sigma` and cancel upon subtracting the `\sigma`-conjugate relation.
- **§6.4**: Removed the erroneous Hodge--Tate weights `\{0,1,2,3\}` and cited
  \cite[Lemma~2.2]{BST} (see also \cite[Prop.~3.2]{SS-families}) using
  irreducibility and non-vanishing `(3,0)`-component of the `\Q`-Hodge structure
  `P_* H^3(E'^3(\C), \Q) = \Sym^3 H^1(E'(\C), \Q)`.
- **§6.5**: Replaced the erroneous field containment `L_0 \subset L_N` with the
  compositum `L_0 L_N` and its Galois closure `\widetilde{L}_N` over `L_0` (a
  `2`-extension), giving
  `\Gamma_{17}(17^r) \subset \rho_{17^\infty}(G_{\widetilde{L}_N}) \subset \rho_{17^\infty}(G_{L_N})`,
  and included the short exact sequence `0 \to T \to V \to V/T \to 0` justifying
  uniform `17^r`-annihilation of torsion in `H^1(L_N, T)`.

## 7. Bundle & exposition (§7–8)

- Narrowed the `p_0 = 673` witness in both `c1394_checks.py` (`j1727_landen_graph_witness`
  with explicit `scope` field) and §5 of the manuscript to a finite-field Landen
  graph witness.
- Added symbolic checks for `u = 49` survival, `E^{\mathrm{Sch}}_{t-2}`
  discriminant, `\pi_t`, `\eta_t`, and full `(x, y)` Landen formulas; regenerated
  `c1394_checks.json` and `SHA256SUMS`; verified `bash notes/C1394/bundle/replay.sh`
  passes byte-for-byte.
- Tightened the abstract; removed the "Status." sentence; acknowledged Nori/Schoen
  isogeny-orbit antecedents in the introduction; structured the proof into the
  five named lemmas (`lem:cover-connected`/`lem:4torsion`, `lem:global-cycles`,
  `lem:specialization`, `lem:chebotarev`, `lem:permutation-return`); replaced
  `2`-torsion notation `P_0, P_1, P_2` with `T_0, T_1, T_2`; separated congruence
  depth `r` from induction index `q`; fixed arithmetic Frobenius convention;
  removed private repository paths, task IDs, and wide checksum table from the
  manuscript; added closing `\Qbar`-isomorphism sentence for arbitrary `E` with
  `j(E) = j`.
- Verified PDF builds cleanly with 0 errors, 0 warnings, 0 undefined references,
  and 0 overfull hboxes, and verified the mandatory AI assistance disclosure has
  zero diff against `papers/sym5-griffiths-density/sym5_griffiths_density.tex`.
