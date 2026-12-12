# A · Closed sunset arithmetic · Review disposition

12 December 2026 · Private coordination record

**Keep A first.** The ChatGPT report `~/Downloads/A-sunset-closed-review.md` (SHA-256 `8a0a47b48cf136f647ba62a31c407cd9cefd1b4b5c0573d41cda8903b0d619eb`, read in full) recommends minor revisions. All three ZIP members agree byte for byte with the tracked PDFs at `0a2fadbfb4e7e454252f5537f88bbe5dc583de09`. Its reading record covers C1458 pp. 1–20, C1459 pp. 1–14 and the earlier C1455 pp. 1–10. It does not cover the assembled release or the uncut extension. It reports hand checks, not a separate integral basis calculation. No claim of priority.

## Changes to carry into the public text

1. **C1459 Part I §2, p. 3.** Keep both inclusions. C1458 Lemma 7.2 puts the constructed conjugates in the momentum image. It does not exhaust the image. The existing text already links Goto's public theorem and describes sliding the radial access. Remove the private filename and make the loop transport explicit. Use the following argument.

   In [Goto, §5, Theorem 5.2](https://arxiv.org/pdf/1403.1654v4#page=8) put $m=n$, $x_i=q_i$. The positive base points with $\sum_i\sqrt{q_i}<1$ form a simplex in square-root coordinates. Along a path in this simplex each coordinate turn stays off the discriminant by the triangle inequality. The diagonal meridian transports to our radial meridian because the open positive face $\sum_i\sqrt{q_i}=1$ meets no other signed factor and the radial direction is transverse. Reversing orientation inverts a generator. In a word in these loops, gather the coordinate turns on the right by conjugating the meridians. Each meridian has zero coordinate winding. On $q_i=m_i^2/s$ all winding numbers are $-\operatorname{wind}(s)$, so the final turns act by a single power of $U$. Compute these integers before passing to the monodromy representation.

2. **C1459 Part I §6, p. 6.** Keep the direct [Bass–Milnor–Serre, §14, Theorem 14.1](https://www.numdam.org/item/PMIHES_1967__33__59_0.pdf#page=72) link in place of the additional private pointer. Invoke the preceding kernel description over $\mathbb Q$ with $S=\{\infty\}$. The real place gives trivial congruence kernel for symplectic rank at least two. Apply this only after finite index has been established. Three edges uses the separate elementary argument.
3. **C1458 §4, p. 8.** Display $W_0H^h_{\mathrm{lim}}=\operatorname{im}(\log U)^h$ on rational cohomology in the identification used there. The simplex class is nonzero by the unit intersection. That pairing also establishes primitivity, which does not follow from the rational equality alone.

The first two dispositions were compared against `notes/C1459/2026-12-12-congruence.md` §§2, 6 and the prior source checks `2026-12-12-generators-source.md` and `2026-12-12-csp-source.md` in the same directory. Those files supply the partial primary reading records and hashes. The third was checked against `notes/C1458/sunset/sunset-monodromy.tex` at the barycentre argument. These are proposed release edits. The private PDFs remain pinned.

## Scope guard

The five-edge conclusion assumes positive masses with distinct subset sums. The reviewer supports least ambient level 48 and index $(3^{12}-1)2^{56}|\mathrm{Sp}_{12}(\mathbb F_2)|$. Keep lattice index 192, winding quotient order 24 and discriminant action order six separate. Do not extend congruence to all collision cases. The report leaves parts of the analytic background and even-edge orthogonal input unchecked. Reconcile the dependency with the public `sunset-order`, retain the source comparison, and submit the assembled text for its fresh read.
