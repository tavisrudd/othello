# C1445 · Algebraic monodromy and nonlinear order · 11 December 2026

**10 sources read at full text in this pass** (targeted theorem and proof checks in complete PDFs, 9 new cache entries and 1 existing PDF reopened). Zero readings credited from earlier audits. Scope is §§7–8 of 2026-12-11-minimal-differential-order.md, conditional on its family calculations. This is evidence for the lead audit. No priority verdict, family search or forward-citation inference.

**Bottom line.** The even group including every shear is a direct theorem application. The odd group follows by combining a quotient criterion with an extension argument, or by adapting an existing Lie algebra proof. Once the group and physical vector are known, both nonlinear orders follow from differential Galois theory. The application still needs the actual period span, pairings, radical and scalar kernel, and a nonfixed vector on *each* interval.

## §7 · What imports directly

1. **Even.** In [B] take the field $\mathbf C$, space $W$, directions $S=\{V_k\}$. Each nonzero local coefficient gives **all** parameters in $x\mapsto x+aB(V_k,x)V_k$ in the closure, since integer multiples are dense in the affine line in the Zariski topology. Equation (3) puts every direction outside $R$ and connects the spanning set. [B] Thm 7.1 now gives the strict isometry group itself. Thm 6.4(ii) applied to $W\to H=W/R$ gives precisely $\operatorname{Hom}(H,R)\rtimes\operatorname{Sp}(H)$, and Thm 6.5 gives transitivity off $R$ already. [J] restates the orbit result. No integral index follows.
2. **Odd.** [D] treats a possibly singular symmetric form and fixes its kernel pointwise. Its standard simple roots form a basis with $4\cos^2(\pi/m)\le4$ for the adjacent coefficient product. Here $\sum V_k=0$ and $(k+1)(n-k)>4$. Neither its theorem nor [L]'s irreducible Coxeter criterion directly supplies (5). But [D] Lemma 7 and the second case of the proof do supply the mechanism. Its $X_{u,v}(x)=B(u,x)v-B(v,x)u$ differs by sign from §7. A radical entry gives a shear, and the common-index bracket gives the outer pair after normalization. The missing starting pairs come directly from §7's trace $(k+1)(n-k)-2>2$.
3. **Independent import for odd, also works for even.** Apply [X] on **$H$**. Normalize to norm 2 for reflections or absorb transvection scalars by square roots. Saturate the finitely many directions under the quotient closure $M$ to meet the finite-union-of-orbits hypothesis. Conjugation keeps the generated closure unchanged. An invariant subspace with a nonzero vector contains a direction by pairing and subtraction, then every direction by (3). This excludes the proper invariant alternative. The trace excludes the finite orthogonal alternative. Thus $M=O(H)$ or $\operatorname{Sp}(H)$. These criteria alone say nothing about the shears.
4. **Why all shears follow.** Apply [E] Cor. 3.4.1 in representations of the full closure to $0\to R\to W\to H\to0$. Its kernel over $M$ lies in the additive group $\operatorname{Hom}(H,R)$. Its Lie algebra is $H^\vee\otimes R'$ for some $R'\subseteq R$ by simplicity of $H$ and triviality of $R$. The corollary kills the extension class modulo this submodule, i.e. $W/R'\to H$ splits equivariantly. If $R'\ne R$ the inverse image of a complement is a proper invariant subspace containing a nonfixed vector, impossible by §5's direction argument. Hence all shears occur in characteristic zero. Equivalently, $W/R'$ factors through the reductive quotient and splits. [M] gives related filtered formalism. No weight filtration is needed here.

## §8 · Order, invariants and base change

**Auditor's deductions from [S, A].** For $K=\mathbf C(t)$ and $g=f^{(s)}$, take the scalar equation of order $r_s$. Its solutions are $W_s$ by §6. Regular singularity passes to the scalar system by rational jet rows and the quotient. Thus [S] identifies the Galois group $G$ with projected monodromy closure. In its Picard–Vessiot field the subgroup fixing $K\langle g\rangle$ is $\operatorname{Stab}_G(g)$. Applying [S] Cor. 1.3.21 over both base fields and subtracting gives
\[
 q=\operatorname{trdeg}_K K\langle g\rangle
 =\dim G-\dim\operatorname{Stab}_G(g)=\dim Gg .
\]
For the first equality the first $q$ jets are independent by minimality, the next algebraic, and differentiating its separable minimal polynomial determines all later jets. [A] gives the stronger orbit-closure description after trivializing the solution algebra. This uses a **single solution**. The whole Picard–Vessiot field can have larger transcendence degree. [F] is a concrete lower-rank comparison.

All maps $H\to R_s$ lift. For nonzero projection the orbit has dimension $\dim R_s+b$ in the alternating case, $\dim R_s+b-1$ in the symmetric case, including a nonzero null vector for $b\ge3$. This gives $r_s,r_s-1$ without a separate jet-projection lemma. In the latter case the jet matrix $Y$ gives $Y^{-T}B_sY^{-1}$ fixed by $G$, hence rational by [S]. The resulting quadratic has order exactly $r_s-1$ by the dimension bound. The value of its constant still requires the family normalization in §10.

**Finite pullback.** Algebraic base change preserves transcendence degree, so nonlinear order persists even without connectedness. Linear order needs more. Finite-index continuation retains $G^\circ$ as in §8 (compare [S] Cor. 1.3.10(3)). The same orbits span $W_s$ since $SO_b$ still suffices for $b\ge3$ by determinant correction and the shears remain. Thus linear order persists too. [S] Prop. 1.3.28 then identifies proper monic right factors with subspaces of $R_s$, all already defined via polynomial Wronskians over $K$. Treat $n=3$ separately by the arcsine formula. The chain rule is triangular with invertible diagonal off ramification for the pullback of **$g$** over the common field. This gives neither descent to a smaller rational field nor a claim about differentiating after substitution.

## Source register

Access via shared litcache on 2026-12-11 local time. Each key checked with `get` before retrieval, SHA-256 recomputed on PDF bytes. arXiv entries are preprints from `https://arxiv.org/pdf/<id>`, consulted through extracted text. [M] alone was already cached. Versions below are the ones assessed.

- [B] **full text** · Brown & Humphries, *Orbits Under Symplectic Transvections I*, published scan [author copy](https://groupoids.org.uk/pdffiles/brown-humphries1.pdf), pp. 517, 519, 527–529, Thms 6.4–6.5, 7.1. Verified directly on page images (no text layer). `10.1112/plms/s3-52.3.517` `ea4fa4e496a959073a50ccc351d08453fe908d91e79c5898b651b2ed58bbe124`
- [J] **full text** · Sjöstrand, *Orbits under Dual Symplectic Transvections*, v1, §1 Thm 1.1 and §8 Thm 8.3 (affine generalization). `arXiv:2312.03933` `5f36b160a165d4c020e7b03bcb37c585102d3299af41e79d4fa7f9976573c130`
- [D] **full text** · Benoist & de la Harpe, *Adhérence de Zariski des groupes de Coxeter*, published Cambridge PDF, §§1–2 and pp. 1362–63 Lemma 7 and proof of theorem. `10.1112/S0010437X04000338` `dac9a4a56245926d6b7912e26b41a69ce1b3367cf11bdd4ce9843422de9dcc37`
- [L] **full text** · Audibert, Douba, Lee & Marquis, *Zariski-Closures of Linear Reflection Groups*, v1, Thm 1.1(1) and following attribution. Irreducibility fails on $W$ when $R\ne0$. `arXiv:2504.01494` `8d24cf2b343628920b193f4e2d8456c29e39bb0354decaee8016687a3d47ea24`
- [X] **full text** · Xu, *Zariski density of monodromy groups via a Picard–Lefschetz type formula*, v2 with corrigendum, §4.2 pp. 20–21 Props 4.3–4.4. Correction notice concerns Prop. 4.2, unused. `arXiv:1609.04165` `d9198895de8782d4b4ede5a1405df9666c1ac2908258090340d9dea89da06b8f`
- [E] **full text** · Eskandari & Murty, *The fundamental group of an extension in a Tannakian category and the unipotent radical of the Mumford-Tate group of an open curve*, [author manuscript](https://newion.uwinnipeg.ca/~peskandari/On_the_fundamental_group_of_an_extension.pdf), §1 (2), Thm 3.3.1, Cor. 3.4.1 and historical Remark 3.4.2. `10.2140/pjm.2023.325.255` `1e40f8379c2126e60f196f0f643bcbabe9f95d80280adadc28c0220b2099a954`
- [M] **full text** · Eskandari & Murty, *On unipotent radicals of motivic Galois groups*, v1, §1.3 (3)–(4), §4.8 (*) and Thm 4.9.1. `arXiv:2201.05708` `db02f6303b584be5e0762933c8461d5c5d5896fc67c068179e0a943534be0131`
- [S] **full text** · Singer, *Introduction to the Galois Theory of Linear Differential Equations*, v2, Thm 1.3.9, Cors 1.3.10, 1.3.21(1), Props 1.3.27–28. `arXiv:0712.4124` `36dbff78cc7983f519f5e1186cd6738a84c68745df52e9f34692cd35c78a153f`
- [A] **full text** · André, *Solution algebras of differential equations and quasi-homogeneous varieties*, v2, §2.5 (2.1), Thm 3.2.1(1)–(2) and proof, Remark 3.2.2 on reducibility. `arXiv:1107.1179` `7e7945bec322812105b5ad216b18ec2e498f87826662a0aaf81085634e6b1713`
- [F] **full text** · Bornemann, *Algebraic Independence of an Airy Function, Its Derivative, and Antiderivative*, v3, Thm 1 and Singer appendix Thm 2 and application pp. 4–5. For $U'=u,\ u''=zu$, independence of $U,u,u'$ gives order three for $U$ since $U'''=zU'$. Different equation, same one-fixed-direction phenomenon. `arXiv:2502.11852` `a84b5ba71f3392e15221b6bbca8f731b2acc1d91c7faa55637ad99cd7f92924c`

## Search boundary

OpenAI web search, 2026-12-11 local, medium responses. First up to ten result headers per query (title or heading and URL, snippets selectively for triage), 218 hits counting repeated works and page hits. Retain connected generation with possible radical, reflection density, extension kernels, single-solution algebra or orbit, regular singular comparison and concrete derivative independence. Prefer primary statements with checkable hypotheses. Exclude arithmetic-index-only, finite-field-only and unrelated difference equations. Stop after these windows and the ten PDFs. Numbers below are query ID and number screened. Letters mark routes to retained texts.

```text
01 10 D,L Zariski closure degenerate bilinear form radical reflections Benoist de la Harpe theorem Coxeter
02 10 -   monodromy transvections "radical" Zariski dense degenerate symplectic vanishing lattice group
03 10 A   differential Galois "orbit" "transcendence degree" solution derivatives algebraic independence dimension stabilizer linear differential equations
04  7 A   site:arxiv.org "Solution algebras" André differential equations quasi-homogeneous
05  1 L   site:arxiv.org "Zariski-closures of linear reflection groups"
06 10 -   Deligne "transvections" "radical" Zariski closure vanishing cycles degenerate alternating form Janssen A'Campo monodromy Sp
07 10 F   site:arxiv.org differential Galois "algebraic independence" derivatives solutions classical groups Sp SO Siegel Shidlovskii
08 10 -   "vanishing cycles" "degenerate" Deligne monodromy Zariski closure transvections Sp general intersection form Lefschetz pencil
09 10 -   site:arxiv.org "Schlesinger" "monodromy" differential Galois theory introduction Singer fixed field theorem
10  6 X   site:arxiv.org "transvections" "Zariski" connected graph symplectic group Lie algebra transvection lemma Lawrence Venkatesh
11  6 -   site:arxiv.org "reflections" "Deligne" Zariski closure irreducible orthogonal group monodromy infinite Picard Lefschetz
12 10 S   site:arxiv.org Singer introduction Galois theory linear differential equations 0712
13  6 X   site:arxiv.org 1609.04165 Xu Zariski density
14  7 -   site:arxiv.org "degenerate" "Zariski closure" radical reflection groups reduced Tits form reflections Benoist de la Harpe Lie algebra
15 10 J   "degenerate symplectic" "transvections" monodromy Zariski closure vanishing lattice radical alternating generated
16 10 J   "transvections" "degenerate" symplectic vector space group generated graph connected over fields transvections radical Janssen Hall
17 10 -   site:arxiv.org unipotent radical differential Galois group completely reducible extension order linear differential equation Hom Bertrand
18  8 -   site:arxiv.org monodromy "transcendence degree" Picard Fuchs periods algebraic independence derivatives orbit dimension Abelian integrals Wronskian
19  1 J   site:arxiv.org "Orbits under dual symplectic transvections"
20 10 M   site:arxiv.org "unipotent radical" extension tannakian category semisimple object minimal subobject Bertrand theorem Hardouin Eskandari
21  6 -   site:arxiv.org vanishing lattices "radical" symplectic group transvections integral Janssen
22 10 B   Brown Humphries 1986 transvections orbits symplectic group 6.5 pdf DOI
23 10 -   "differential Galois group" "orbit" "algebraic independence" solution derivatives dimension of orbit Siegel transcendence degree ordinary
24 10 -   "algebraic differential equation" "differential Galois group" "lower order" algebraically independent derivatives minimal order solutions irreducible
25 10 -   Picard-Fuchs equations "algebraic independence" periods derivatives symplectic orthogonal monodromy nonlinear lower bound order
26 10 E   "The fundamental group of an extension in a Tannakian category" pdf Eskandari Murty
```

All ten selected PDFs accessible. Search windows count returned records only. A failed preliminary parse was discarded. MathSciNet, zbMATH Open, Google Scholar and systematic non-English searching NOT COVERED. Earlier attributions behind [X] and [E] were not traced to first publication. No exclusion of other formulations or family-specific precedents follows.
