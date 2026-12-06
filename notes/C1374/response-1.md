# C1374 response to cold referee read 1 (2026-12-06)

Manuscript: `papers/sym5-griffiths-tower/`. Report: `notes/C1374/coldread-1.md`.
Gates after the revision: `make -C papers/sym5-griffiths-tower` and `... release-check` pass
(four certificates replayed, 24 statements and 13 imports checked, PDF byte-identical to a clean
build).

## Title (exposition comment and Major 2)

The title is unchanged pending Tavis's decision. The referee's suggested title is:
"Induced Galois representations in the symmetric-fifth Griffiths group of the fifth power of an
elliptic curve".

## Major comments

1. **Dependence on the companion.** No second tower at 653 in this round. The dependency is now
   stated sharply in three places. The abstract says "The proof is computer-assisted" and names the
   imported value, with enumerations of lines over F_23 and a computer-assisted calibration. The
   README lede says the same. The Dependencies paragraph opens with "Theorem 1.1 is computer-assisted,
   and it depends on [RuddSelmer] through one value". The companion is pinned by version and commit
   in the bibliography and the appendix (minor 12). **Deferred:** an independent nonvanishing route,
   a tower at p = 653 where Λ_653(cl B) ≠ 0, is left to a follow-on.

2. **Positioning.** A new paragraph directly after the theorem covers three points. First,
   Griff^3(E^5) contains Griff^2(E^3), and Shnidman–Sweeting prove the latter infinite-dimensional
   for 100% of their family. Second, classes from E^m with m ≤ 4 have zero Abel–Jacobi image in the
   Sym^5 summand, and their theorem does not apply to 176c2. Third, the companion gives two
   independent classes A and B in the summand (Proposition 5.3 there, read). It then states what this
   paper adds: infinitely many classes, the induced-module structure, and exact fields of
   definition. The paragraph says "the cited results give no further class in this summand" rather
   than "nothing was known". An absence claim about the whole literature would need the MathSciNet
   and forward-citation gaps recorded in `literature-audit.md` to be closed first.

3. **Selmer statement: done unconditionally.** The new Proposition `prop:selmer` (Section 5.3)
   proves three things. First, V_E ⊗ ε_n ≅ Sym^5 V_7(E^{Δ_n})(−2). Second, z_n is the Abel–Jacobi
   class of the K_n-rational cycle Π(j∘ψ_n)_*X_{t_n} on (E^{Δ_n})^5. Third, z_n lies in
   H^1_f(K_n, V_E ⊗ ε_n), so H^1_f(K_n, Sym^5 V_7(E^{Δ_n})(−2)) ≠ 0. Each step is proved in the text:
   - At v ∤ 7, H^1(K_{n,v}, V_E ⊗ χ) = 0 for every quadratic χ. Lemma `lem:local-h1` now carries the
     twist. Its proof follows the argument of companion Prop. 4.1(1) (read: stated over Q_p and
     untwisted, so the lemma reproves it over finite extensions with twists).
   - At real places, H^1 vanishes.
   - At v | 7, Nizioł Theorem 3.2 applies to E^5 over O_{F_{n,w}}. I read the theorem: it covers any
     complete DVR of mixed characteristic with perfect residue field, so a ramified F_{n,w} is
     covered. Projection by Π preserves H^1_f.
   - Descent from F_{n,w} to K_{n,v} uses inflation–restriction with B_cris coefficients; an order-2
     group has no H^1 in a Q_7-vector space.

   The L-function statement stays a conditional remark (`rem:bloch-kato`), now phrased for
   L(Sym^5 E^{Δ_n}/K_n, s). The inconsistency with the old Section 3 opening is removed: that
   paragraph now says places over 7 enter only `prop:selmer`. The new import `niziol` is in the
   registry with its conventions.

4. **Lemma separation.**
   (a) Simplified: Fr lies in Gal(L_n/K_n), so ε_n(η) = ε_n(Fr)^{2·3^n} = 1. The returning-branch
   trace comparison is gone.
   (b) **Confirmed by exact computation.** Over F_529 = F_23[i], the root model has 493 points
   (trace 37) at 9 ± 6i and 3 ± 7i, and 567 points (trace −37) at 1 ± 7i. Lemma `lem:sibling` now
   lists all six siblings. Lemma `lem:separation` and Corollary `cor:multiquadratic` are stated for
   all n ≢ 1 (mod 3). A closing paragraph explains why the argument gives no separation at
   n ≡ 1 (mod 3). Theorem 1.1 still needs n ≡ 0, for nonvanishing.
   (c) The paragraph is retitled "What the method reaches". It now says that at residue 13 the local
   group vanishes because the root model is the unramified quadratic twist of a trace-3 curve, which
   negates the eigenvalues on the odd power. At residue 1 the local group is nonzero but a marking
   hits s = 1, so the method is silent. The paper does not decide those depths. The intro mechanism
   paragraph is changed to match.

5. **Explicit transport fields.** New Proposition `prop:twist-product` gives
   Δ_n ≡ ∏_{m<n} a(t_m) b(t_{m+1}) mod squares, with a(t) = (t−5)(t+3)(t²+18t−27) and
   b(t) = (t−5)(t+243)(t²−486t−19683). It also shows that a(t)b(729/t) ≡ δ(729/t), so the unused
   twist factor δ (now labelled `eq:twist-factor`) is the Fricke edge of the same formula. The
   depth-one data follow the proposition:
   - g_w(X) = X³ + 3⁹·101²/11³·X² − 3¹⁴·37/11²·X + 3¹⁸/11.
   - K_1 = Q(∛2), with t_1 = −729(91809 + 72888α + 57832α²)/11³ and α³ = 2. At the prime where
     α ≡ 16 mod 23, t_1 has residue 1.
   - Δ_1 ≡ 1291 − 796α + 197α². Its norm is 17·29·43·112657, so [F_1:K_1] = 2.

   The certificate also checks the formula against all six local trace signs at depths 1–3.
   **Open (not in the paper):** an explicit F_3 = K_3(√Δ_3) of degree 54 (K_3 has degree 27), and
   the referee's question whether ∏_a ε_n^{τ^a} is trivial on N_n, which would sharpen
   `cor:multiquadratic`. Neither was attempted in this round.

6. **Lemma transport.** The unproved cycle-level claim is dropped for isogenies. The lemma now
   states cl(Π(ψ^{×5})_*Y) = ψ_* cl(Y), proved through the Hochschild–Serre functoriality of
   pushforward and Π. It keeps the cycle-level identity only for isomorphisms, where it is immediate
   and is what B = κ_*X_w needs. β_n already carries Π.

7. **Mackey/Clifford.** The citation is added before Lemma `lem:amplification`:
   [SerreLinear, §7.4, Proposition 23 and §8.1, Proposition 24]. The section and proposition numbers
   were verified in a GTM 42 copy (1977).

## Minor comments

1. The text now says which hypotheses are the companion's (Prop. 2.4: char 0, smooth V_s,
   nonsingular D_s and R_t). It also says the two further conditions (nonzero θ, m; nonempty
   incidence open) are added here.
2. "a power of a Frobenius element" is now used in the abstract, the README and the intro.
3. ψ_n is now κ ∘ r̂_n ∘ ι_n, where r̂_n is dual to the K_n-isogeny E'/C_w → E'/C_{n+1}. Its degree
   is 3^n; the old composite through q̂_{n+1}, φ̂_w had degree 3^{n+2} and factored through [3].
   Lemma sign was updated.
4. "P_n-integral and a P_n-unit".
5. det A = det(F_13 − I)/9 = #E'(F_13)/9 = 2. E' is identified as 176c1 (LMFDB 176.a2, j = 8192/11,
   checked on LMFDB), 3-isogenous to E = 176c2.
6. Section 3 is retitled "Cohomological inputs and local classes at 23". Its opening flags
   Lemma torsion-free as the global input. The unused eta-quotient is removed, and J_3, J_1 refer to
   eq. `eq:root-quotient-j`.
7. Theorem 1.1(2) now says "rational Griffiths class" and adds that the stabilizer of the line Qβ_n
   is G_{K_n}, with a proof line.
8. In the base-change proof, the C_i are taken geometrically connected, and Stein factorization
   keeps the fibres geometrically connected after shrinking.
9. Section 5.1 now quotes S–S Theorem 13.2's hypotheses: q > 2 with v_q(t) > 0; p ≡ ±5 mod 12 with
   v_p(t−1) > 0; and 2-adic image I + 2M_2(Z_2). These were read in the cached arXiv text. The
   intro cites "Theorem C (Theorem 13.2) and Remark 13.6".
10. `verification/README.md` now says which tower23 outputs the manuscript uses and lists the
    remaining ones as auxiliary checks that the manuscript does not use. The appendix points to it
    and describes the new fourth program.
11. Lemma return now shows the leading coefficient θ(θ³+3θ²−27θ−54)/m³ is a 23-unit at both
    markings (the cubic factor reduces to 11 and 10), so separability lifts. The formula is
    displayed in Section 2.1 and checked in the certificate.
12. The companion is pinned at v0.6.0, Git commit 0fb7435d5fd4ec66cf192887230657c020f235b7 (remote
    tag read with `git ls-remote`), in refs.bib, the appendix and the README.
13. Notation:
    - z → t throughout Section 2.
    - Eta-quotient τ, η removed.
    - The permutation in Π is renamed ϖ.
    - The Frobenius endomorphism in the detector is Fr_p.
    - Lines on the cubic are ℓ (the detector log variable is c).
    - Incidence polynomials are sans-serif P, A, B.
    - The hyperplane H is no longer named.
    - In Prop. level, the matrix M → A, D → D_0, U → u.
    - In Lemma sign, the divisor is 𝒟; in the amplification proof, U → W'.

    Remaining symbols (H for Gal(L_n/K_n), L for local fields in lemmas) are local and
    distinguished by context or subscript.
14. U_{n,7} = U_n ⊗_Q Q_7 is defined in Corollary shapiro.

## Other report points

- **Related work added.** All bibliographic data were read, none taken from memory; see
  `literature-audit.md`, revision section.
  - Buhler–Schoen–Top, from zbMATH 1089027, stated at the review's strength.
  - Schoen 1995 (ASENS 28, 1–50), from the first page of the cached copy.
  - Ellenberg–Logan–Srinivasan, arXiv:2412.02015v1, from the arXiv abs page.
  - Bertolini–Darmon–Lilienfeldt–Prasanna (Math. Z. 298, 2021).
- **Attribution.** The Lilienfeldt sentence is corrected. BDLP proved infinite rank for Kuga–Sato
  × CM curve. Lilienfeldt 2024 proved it for products with powers of a CM curve (arXiv v3 abstract).
  The unverified clause about isogeny indexing is dropped.
- **Pinpoints of last round's imports.**
  - Serre–Tate Theorem 1 is kept. It was verified as the Néron–Ogg–Shafarevich criterion in the
    published Russian translation (Matematika 15:5, 1971); the English original was not read.
  - Mumford §5 is dropped. Only secondary sources were reachable, so the seesaw theorem is cited by
    name (registry pinpoint updated).
- **Reference for Griff over Q̄ → Griff over C.** The paper keeps its own spreading-out proof (now
  with the connectedness fix). No external reference was added.
- **Companion Thm 3.2(3) not refereed.** This is unchanged and is covered by the dependency
  statement of Major 1.

## Computations (rules: native Ergodis first, then Evolve, then Python/PARI)

- **Native Ergodis** (`notes/C1374/ergodis-siblings/`): the six sibling counts over F_529. The
  method is the Ergodis `PrimeQuadraticCharacter` census over F_23, using
  χ_529 = χ_23 ∘ Norm; Ergodis's own finite fields stop at order 256.
  - Replay: inside `nix develop ~/src/ergodis/nix`, run
    `bash notes/C1374/ergodis-siblings/replay.sh $ERGODIS_RLIB` (rlib `libergodis-ec1a4cab75a864ea`,
    Ergodis 17785ddd, rustc 1.95.0).
  - SHA-256: siblings.rs 3a0f8051…3e69, siblings.json 93d85cb3…a134.
  - Ergodis-Evolve was not used: it refines solver searches, and a character census has none.
- **Paper bundle** (standard-library Python, so the published package replays without Ergodis):
  `verification/arithmetic/transport.py` → `transport.json`, in `SHA256SUMS`, run by
  `bash verification/replay.sh`. It covers:
  - the sibling counts, recomputed by direct enumeration (an independent replay of the Ergodis run);
  - the residue-13 eigenvalues;
  - the twist-product signs;
  - the Φ_s leading coefficient;
  - the depth-one certificate.
  Number-field and F_529 root arithmetic are outside Ergodis.
- **PARI/GP 2.17.3, discovery only:** `notes/C1374/depth-one-discovery.gp` (polredabs, nfroots, the
  square root of Δ_1/h). Every identity it found is certified exactly by transport.py.

## Not done / refused

- No referee claim was found wrong. Every report item was carried out, with three exceptions:
  - the title is held for Tavis;
  - the second tower at 653 is deferred;
  - F_3 and the ∏ ε^{τ^a} question are left open.
