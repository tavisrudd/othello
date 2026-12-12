# C1445 · Airy powers and the angular law · 11 December 2026

**4 full texts, 4 partial reads, 5 abstracts.** All coverage below is from this pass. Zero reads carried over from earlier audits. Private comparison with §11 of `2026-12-11-minimal-differential-order.md` (local working copy, partial, §§1 opening and 11, SHA-256 `a48c78be79f33851ecc3b62293836bfeaec8983459f3304640aa436d5b7b86d3`). Counts exclude that target.

**Finding.** The cubic and quartic Fourier kernels are explicit in [M]. At three, [B] already evaluates the exact radial transform of the circle average. At four, the kernel gives the law after a phase correction and inversion. I found no identification of the centered sphere or sample skewness for variable $n$ in the material examined. This comparison concerns the auxiliary identity alone.

## Formula check (my substitutions)

With $H_n=\mathcal F[\mathrm{Ai}^n]$ in §11's sign convention, $A=2\pi\mathrm{Ai}$ and $S=|S^{n-2}|$, §11 gives
\[
 \widehat U(s)=\frac{2\sqrt n(2\pi)^{n-1}}S e^{ins^3/3}H_n(-ns).
\]
Equivalently the two inversions combine into
\[
 U(r)=\frac{2n^{1/6}(2\pi)^{n-1}}S
 \int_{\mathbb R}\mathrm{Ai}(x)^n\mathrm{Ai}(n^{2/3}x+r/n^{1/3})\,dx .
\]
Use the oscillatory integral in §11 with $z=n^{1/3}s$, interpreted distributionally. This gives a second search criterion, a shifted, differently scaled extra factor. For $r>0$ divide by $r^{(n-3)/2}$ to recover $\Phi(r^{3/2}/(3\sqrt n))$.

* **Three.** In [M] (1.4), $t=3|s|$ takes the Bessel argument $4t^3/27$ to $4|s|^3$ and the corrected phase to $-4s^3$. Thus with $a=3\sqrt[3]2$,
  \[
  \widehat U(s)=\sqrt{8\pi|s|}e^{-4is^3}
  [J_{-1/6}(4|s|^3)-i\,\mathrm{sgn}(s)J_{1/6}(4|s|^3)]
  =2a E(0,0,as)
  \]
  in [E]'s normalization. In [B] (2.1) use $z=-as$ and multiply by $a/\pi$. Setting $r=a\rho^2$ in their $2\pi\int_0^\infty \rho J_0(\rho^3)e^{iz\rho^2}d\rho$ gives exactly $U(r)=J_0(r^{3/2}/(3\sqrt6))$ on the positive half-line. Hence $\Phi(u)=J_0(u/\sqrt2)$, the arcsine law on $[-1/\sqrt2,1/\sqrt2]$. The statistical interpretation is mine.
* **Four.** [M] (1.5) has $3J_0(t^3/32)\sin(xt+5t^3/96)+Y_0(t^3/32)\cos(xt+5t^3/96)$ with prefactor $-1/(16\pi^2)$. Taking the negative frequency for $s>0$ gives
  \[
   \widehat U(s)=-\tfrac{\pi}{2} e^{-2is^3}
   [Y_0(2|s|^3)+3i\,\mathrm{sgn}(s)J_0(2|s|^3)] .
  \]
  The logarithmic singularity is locally integrable. This still requires inverse transformation and division by $\sqrt r$. Neither displayed Fourier kernel by itself is the characteristic function.

## Sources and access

PDF keys below are shared litcache keys. All seven were misses on lookup, added and rehashed against the manifest. Hashes are SHA-256. Depth describes the version actually read. Full texts were examined across sections with detailed checks at the cited formulas.

* [M] **full text**, Moslehi & Ansari, *Integral representations of products of Airy functions related to fractional calculus*, journal PDF (2015), `10.7153/jca-07-10` `90821e9633a3550176b86c7e48972feb2c9b94bfc6bdcfb0870f830abaa1f9b4`. P. 99 (1.3)–(1.5) cover powers 2–4. §3 (3.1), (3.21) treats positive arguments, obtaining arbitrary powers through ratios raised to a power. That operation does not give $H_n$.
* [B] **full text**, Berry & Howls, *Axial and focal-plane diffraction catastrophe integrals*, author-hosted published PDF (2010), `10.1088/1751-8113/43/37/375206` `03830124c3627a54ee4655158cc2d69265f5c8c4c6b00ca4e098baa58fdca5ce`. (1.4), (2.1), Appendix A give the axial integral and evaluation. (2.2) gives large-$|z|$ asymptotics, hence large-$|s|$ for $\widehat U$, a different limit from large argument of $\Phi$.
* [E] **partial**, Abramochkin & Razueva, *Elliptic umbilic representations connected with the caustic*, preprint `arXiv:2011.03672` v1 `9864ce697dc0d33c49773747750464666446391f8529becb6f6a5483b2f0dd3d`. Abstract, §1 (1.1)–(1.4) and ref. 2. Opposite quadratic sign and $1/(2\pi)$ relative to [B].
* **full text**, Abramochkin & Razueva, *Mellin transform of quartic products of shifted Airy functions*, preprint `arXiv:1512.08436` v1 `332bab09091268953fb21094ca6615a74358f1babe1919a748cd92d120fc1a9c`. §2 (2)–(8) squares a quadratic oscillatory representation and integrates $x^{\alpha-1}\mathrm{Ai}(c+x)^4$ over $x>0$. At $\alpha=1$ varying $c$ gives the tail, whose negative derivative restores the fourth power. The unshifted value alone loses that dependence.
* **full text**, Temme & Varlamov, *Asymptotic expansions for Riesz potentials of Airy functions and their products*, CWI manuscript 14389A, `10.1088/0031-8949/2009/t136/014005` `aa5b98973346d4bc6048f726341e5de55a00099b2c3d5a16fdb07ddbf54b4cdb`. Thms 1–3, §5 (33)–(38) reduce pairs and treat $x\to\pm\infty$ and Hankel transforms. The multiplier $|\xi|^\alpha$ differs from the cubic phase.
* **partial**, same authors, *Asymptotic expansions for Riesz fractional derivatives of Airy functions and applications*, CWI manuscript 14049A, `10.1016/j.cam.2009.05.029` `192c4e232826dd2bb577c469bb975a01e7fbcff349160936b9d74a3156450aa6`. Opening and §2 Thm 1 (2.7)–(2.9), same square and mixed pair reduction.
* **partial**, Laurenzi, *Integrals containing the logarithm of the Airy Function Ai'(x)*, preprint `arXiv:1712.10332` v1 `91577a73ede3d9373a5225cacabfe4bad7d75e3ec0121710fa3ef2b7e829ba4a`. §2.1 opening definitions, generalized Stieltjes integrals with weights $(x+a)^{-n}$ on the positive axis, fixed squared factors.
* **partial**, Abramochkin, *Mellin transform of shifted Airy functions and of their products*, published 2024 text via ResearchGate 376505025, DOI `10.1080/10652469.2023.2291811`. Introduction roadmap and §5 (5.5)–(5.6), p. 203. Announces the cubic Mellin analogue and relates it to a three-beam transform. (5.6) integrates a single shifted Ai against $K_0,Y_0$. Publisher PDF returned 403.

**Access gaps** (HTML only, no PDF hash). The following four journal articles were accessed via Springer abstracts. Subscription previews blocked the PDFs. For the three Reid articles the specific formula attribution is **secondary only** via [M] p. 99 and refs. 22–24, with no verification of their original normalizations.

* **abstract/metadata only**, Laurenzi, *Moment integrals of powers of Airy functions*, `10.1007/BF00942815`, abstract display. Positive-axis $x^k$ moments of arbitrary powers of Ai or its derivative. ResearchGate 225217580 also yielded only the abstract and a scan cover, download blocked.
* **abstract/metadata only**, Reid, *Integral representations for products of Airy functions*, `10.1007/BF00944750`, product integrals and Mellin evaluations, compare [M] (1.3).
* **abstract/metadata only**, Reid, Part 2, *Cubic products*, `10.1007/PL00001481`, Laplace contours with modified Bessel order $1/6$, compare [M] (1.4).
* **abstract/metadata only**, Reid, Part 3, *Quartic products*, `10.1007/PL00001482`, asymptotic constants for integrals, compare [M] (1.5). Alternate PDF endpoints for Parts 2–3 under `10.1007/s000330050052` and `10.1007/s000330050053` returned 404.

Abramochkin & Razueva, *Product of three Airy beams*, **abstract/metadata only**, published 2011 abstract via PubMed 21964079, `10.1364/OL.36.003732`. Two-dimensional field with cubic Fourier phase. Link to (8) **secondary only** via Abramochkin (5.5) discussion above. Optica download yielded no PDF.

## Search log

Web search, 2026-12-11 Pacific, one medium response per query. Counts are returned entries including duplicates, 443 total. Read first 10 titles for rows 1–3, first 5 for row 19 and first 7 otherwise (168). Followed explicit powers, transform kernels, radial reductions and their asymptotics in snippets, prioritizing equal arguments and the requested authors. Screened all 443 titles plus snippets (whitespace collapsed, case insensitive) with `airy.{0,100}(?:skewness|spher(?:e|ical)|(?:arbitrary|nth|n-th|higher|integer|fifth|quintic) powers?)|(?:skewness|spher(?:e|ical)|(?:arbitrary|nth|n-th|higher|integer|fifth|quintic) powers?).{0,100}airy`. Four hits concerned velocity skewness, stellar oscillations and two process statistics. None matched centered sample skewness. Stopped at these windows. An oversized diagnostic listing string indices was discarded. Counts and screening used the saved responses.

```text
26  Abramochkin Airy powers integral transforms Mellin Airy fourth power
25  Laurenzi Laplace transform powers Airy functions integrals products
20  "powers of the Airy function" Fourier transform asymptotics Airy integral skewness
18  "Fourier transform" "cube" "Airy function" product integral Airy functions Ai^3
16  "Airy function" "sample skewness" sphere distribution characteristic function normal
30  Laurenzi Airy functions integrals Airy squared Stieltjes arxiv asymptotic
26  "Fourier transform" powers of Airy functions product Airy functions third fourth power fractional calculus
13  "Moment integrals of powers of Airy functions" Laurenzi DOI pdf
19  "Airy functions" "Fourier transform" third power Airy integrals Reid triple product Abramochkin
28  "Airy functions" integral powers asymptotics "Airy function" moments large powers Airy integrals Airy products
14  "Airy functions" product "bilateral Laplace transform" integral of two Airy functions
19  "Airy functions" "elliptic umbilic" Abramochkin Gaussian Airy integrals triple
18  "powers of Airy functions" "asymptotic" Airy products asymptotic integrals n-th
19  "Airy function" "Airy transform" square integral cube Airy function transform of powers Airy products
14  "Airy functions" "triple product" integral three Airy functions quartic Ai Fourier transform
16  "Integral representations for products of Airy functions" "Cubic products" Reid pdf
16  "Integral representations for products of Airy functions" "Quartic products" Reid Fourier PDF
18  "Integral representations" "higher powers" Airy functions products fifth powers Reid fourier transform quintic
18  "Axial and focal-plane diffraction catastrophe integrals" pdf Berry Howls elliptic umbilic
20  "Airy functions" "three Airy" integral products of four Airy functions different arguments Bessel Reid
13  "Airy transform" "powers" Airy functions "Airy beam" nonlinear cubic Ai^3 product of three Airy beams
19  "skewness" "Airy functions" sampling distribution skewness cubic form uniform sphere Fourier transform powers
18  "Product of three Airy beams" Abramochkin pdf Fourier transform
```

Crossref `/works` DOI resolution by `query.title`, retaining exact title matches. One result each (`rows=1&select=title,DOI`) for the two Temme–Varlamov titles above and `An integral representation for the product of Airy functions` (abstract/metadata only, Crossref journal title and DOI fields `10.1007/pl00001464`, no PDF sought or comparison made). Two each (`rows=2&select=title,DOI,page`) for the first Reid title alone and with suffixes ` Part 2 Cubic products`, ` Part 3 Quartic products`. No other versions inferred. MathSciNet (institutional access), Scholar and zbMATH NOT COVERED. Unread sections and inaccessible originals remain open. No citation enumeration or priority verdict.
