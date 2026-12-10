# C1422 visual check: icosahedral-cubic-pencil (rendered PDF)

Date: 2026-12-09. Source PDF: `papers/icosahedral-cubic-pencil/icosahedral_cubic_pencil.pdf`
(20 pages), rendered at 110 dpi with `pdftoppm` and inspected page by page. No file in the
paper directory was edited. Line numbers refer to `icosahedral_cubic_pencil.tex`.

No broken references (`??`), no raw citation keys, no equation running into the margin, and no
overfull line visible anywhere.

## Per-page findings

| Page | Location                         | Defect                                                                                                                                                  | Responsible construct                                    | Severity   | Suggested fix                                                                                                                                       |
|------|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| 1    | Title                            | Title breaks with the single word "Pencil" alone on line two.                                                                                           | `\title{...}` l.48                                       | cosmetic   | Force a balanced break: `Equivariant Pfaffian Presentations of the\\ Icosahedral Cubic Pencil`.                                                     |
| 3    | Bottom quarter                   | About ten lines of white space after "Theorem B is new."; Section 2 starts on page 4.                                                                    | page builder before `\section{The pencil}` l.247         | cosmetic   | Acceptable at a section start; if wanted, tighten the Earlier-work paragraph or let it run on.                                                      |
| 5    | Table 1 caption                  | Caption is wider than the table and ends in a one-word last line "sign).".                                                                              | `\caption` l.375                                         | cosmetic   | Shorten the caption (move the Klein root sentence into the text) or reword so the last line is not a single word.                                   |
| 7    | Remarks 3.4, 3.5                 | Remark 3.4 starts immediately under the proof's end-of-proof box with no vertical space; Remarks 3.4 and 3.5 run together visually.                     | amsthm `remark` style after proof                        | cosmetic   | Add `\smallskip`/`\medskip` before each remark or define the remark style with `spaceabove`.                                                       |
| 11   | Display of P1, P2                | P2 is set with `\tfrac`, so its numerators and denominators are in script size, much smaller than P1 on the line above; hard to read in print.          | l.846–847                                                | should-fix | Use `\frac` (or `\dfrac`) in a `multlined`/split display, or write P2 = (A/(h−1)^2, −B/(h−1)^3) with A, B displayed on their own lines.             |
| 11–12| Theorem 5.3                      | Theorem heading and lead-in ("Let X_t be a smooth member ... z = h^2.") stranded at the foot of page 11; items (i)–(iii) are on page 12.                | `\begin{theorem}\label{thm:torsor}` l.853                | should-fix | Put `\clearpage`-free glue: insert `\needspace{8\baselineskip}` (needspace package) before the theorem, or `\pagebreak[3]` before §5.3 heading.     |
| 13   | Proof of Prop. 6.1, line 3       | Discriminant pairs typeset as "−3/ − 3", "−12/ − 12" etc.: the second minus is treated as a binary operator, giving a wide space after the slash.      | l.999–1000                                               | should-fix | Write `-3/{-3}` (brace the second term) throughout.                                                                                                 |
| 13   | Bottom                           | About ten lines of white space after "...fifth power of a CM elliptic curve."; Table 2 floated to the top of page 14 and §6.2 followed it.               | Table 2 `[ht]` l.1005 and break before §6.2              | cosmetic   | Use `[htbp]`, or place Table 2 source after the paragraph at l.1026–1028 so it can fill page 13's foot.                                            |
| 14   | Table 2, column D(R_z)/D(E_z)    | Same "−3/ − 3" binary-minus spacing in every row.                                                                                                       | l.1016–1021                                              | should-fix | `\(-3/{-3}\)` etc.                                                                                                                                  |
| 16   | Bottom                           | About nine lines of white space after "Beyond the series, several papers study one structure each on the pencil."; figure and the following table moved to page 17, so the lead-in sentence is separated from its table by a page and the figure. | figure `[ht]` l.1209 and the non-float `center` tabular l.1254 | should-fix | Place the figure `[t]` before the series paragraph (or `[!b]` on page 16), so the "Beyond the series" sentence sits directly above its table. |
| 16   | Poem block                       | Clean: small-caps Roman numerals right-aligned, lines left-aligned, final line bold. No defect.                                                         | l.1199                                                   | —          | —                                                                                                                                                   |
| 17   | Programme-map figure             | Node text fits all boxes; no overlap; hexagon balanced; shaded node VI is distinguishable without colour (grey fill plus heavy border). The centre label "six points" nearly touches the circle boundary. The densely dotted spokes are faint at print size. | l.1215–1224 (`carrier` style, `densely dotted`) | cosmetic   | Add `minimum size=1.6cm` or `inner sep=3pt` to `carrier`; use `dotted, thick` or `gray, dashed` for spokes. Caption could say "shaded, heavy frame". |
| 17   | Pencil-structure table           | Table has no caption or number, unlike Tables 1–2, so it cannot be referenced and reads as loose text.                                                  | `center` + tabular l.1254                                | cosmetic   | Wrap in `table` with a short caption ("Structures on the pencil and the papers that study them") or accept as an inline list.                       |
| 17   | Bottom (Appendix A)              | Appendix A starts mid-page; its evidence table did not fit and moved to page 18, leaving about a third of page 17 blank.                                | non-float `center` tabular l.1286                        | should-fix | Make it a float `table[t]` with a caption (it then can start on page 17 or page 18 top without the gap), or allow it to break (`longtable`/`xltabular`). |
| 18   | Appendix A table                 | No caption or number; columns well proportioned; wrapping fine.                                                                                         | l.1286                                                   | cosmetic   | Add caption "Certificates for each computational claim" if made a float.                                                                            |
| 18–20| Bibliography                     | Ragged-right, consistent. Entry [16] (Okazaki–Yamauchi) has no year, unlike every other preprint entry.                                                 | bib entry for [16]                                       | cosmetic   | Add the arXiv year.                                                                                                                                 |

## Clean pages

Pages 2, 4, 6, 8, 9, 10, 12, 15, 19 and 20 have no defects of their own (page 12 only carries
the continuation of Theorem 5.3 noted above). Abstract, introduction, theorem/proof formatting,
the numbered displays (1)–(5) and the `align`-type displays are clean throughout; Table 1 and
Table 2 have correct booktabs rules and column widths and appear on or after the page of first
mention.

## Overall verdict

The typesetting is publication-ready in substance: no broken references, no overflow, clean
theorem hierarchy, a legible and balanced hexagon figure, and a correct poem block. There are
no must-fix defects. The should-fix items are layout and math-spacing polish: the script-size P2
display (l.846), the stranded Theorem 5.3 lead-in (l.853), the "−3/ − 3" binary-minus spacing
(l.999–1000, l.1016–1021), and the two page-end gaps on pages 16–17 caused by non-floating
tables in the series section and Appendix A (l.1209, l.1254, l.1286).
