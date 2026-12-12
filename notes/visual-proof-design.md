# Visual proof series — design specification

## Identity
A modern mathematical atlas, not an infographic or presentation deck. Each plate explains an inference. Retain the author's terminology, mathematical claims and distinctions between exact geometry, schematic incidence, real realizations and imported results. Use the oscillator companion as a literary calibration reference: imaginative but economical exposition. Do not introduce decorative scholarly vocabulary.

## Format and typography
- A4 landscape (297 × 210 mm); 15 mm side margins, 14 mm top and 15 mm bottom. Two columns each 48.3% of text width, with an open gutter. Full-width sequences are appropriate when comparing related constructions.
- STIX Two Text and STIX Two mathematical family; the reference LaTeX uses the `stix2` Type 1 package. IBM Plex Mono for running labels, numbering and metadata.
- Interior body: 10.5 pt / 12.6 pt; captions: 9.5 pt / 11.5 pt. Use regular-weight serif page headings and subheads; bold reserved for meaningful emphasis and concluding observations.
- Display equations separated from surrounding prose; prefer additional whitespace to boxes when possible. Size mathematical labels to be readable at normal page size, not only on zoom.

## White Atlas palette
| Role | Hex |
|---|---|
| Paper | #FFFFFF |
| Ink | #282820 |
| Cobalt | #254C87 |
| Vermilion | #AD3D28 |
| Ochre | #94712B |
| Caption/secondary ink | #514F45 |
| Subtle rule (7% ink on white, approximately) | #F0F0EF |

The web Atlas edition retains its warm paper #F2EEE3; Carbon is #181819 with ivory ink #EAE4D8. White is the proof-series print background. Use rules as quiet alignment cues, never as heavy panel borders. Figures may use stronger lines where they carry information.

## Mathematical figures
Use deterministic vector drawings from source data or constructions. Distinguish semantic roles by colour **and** shape, stroke pattern, labels or explicit signs. Cobalt generally marks established structure, ochre intermediate or complementary classes, vermilion exceptions or contradictions; local mathematical legends take precedence. Never assume a colour has a universal meaning when a figure defines it differently. Test grayscale, including faint point markers and captions. Use solid, dashed and dash-dot strokes for distinct line families; avoid relying on hue alone. Preserve aspect ratios when scaling figures; use available space before reducing text. A 20–30% increase is a target where the layout allows, not a requirement for every figure.

## Plate anatomy
Running header `VISUAL PROOF / NN / SUBJECT`; narrative heading; one concise orienting sentence; two-column inference sequence; captions adjacent to their figures. Conclude with the existing observation below a faint rule. Page number `n/N` counts proof plates, excluding the cover. No artificial section counts or fictitious scholarly apparatus.

## Cover and publication metadata
Unnumbered cover: narrative title, description `A visual guide to the proof`, formal paper title, author and date. One central mathematical motif with a caption stating what is exact and what is schematic. Use an asymmetrical two-column layout and ample whitespace, without sacrificing legibility. Running series identifier where it is real publication metadata. Link the cover and every interior footer to the GitHub repository landing page, not a source file. Embed descriptive PDF metadata.

## Interactive edition
Use the same typography and palette semantics. Controls reveal an operation (e.g. select a chord, change a matching, inspect a determinant), not dashboard-style cards. Keep figure and caption rules confined to their own grid columns, with a clear gutter. Use responsive navigation with compact breadcrumbs (no Home prefix), 7% separators, and no permanently visible index scrollbar. Preserve keyboard and touch access. Use stable URLs and actual mathematical data.

## Approval checklist
Compile the entire document; preserve proof plate count and mathematical prose except explicitly approved changes. Inspect every page at normal reading size for clipping, overlaps, contrast, labels, spacing and equation legibility; check grayscale, links and numbering. Avoid additional editorial or mathematical changes after the requested refinements are resolved.
