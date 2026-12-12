# The Cubic at the Boundary · companion review

Tavis requested the visual companion to the existing `cubic-theta-notes`
working notes. The manuscript and its claims stay fixed. The
`notes/main/editorial-briefs/cubic-theta-notes.md` reader is an algebraic
geometer interested in the inverse period map. The guide asks whether a
limiting intermediate Jacobian can recover the lines through a node.
The memorable move is to square a frequency, which erases its sign while
preserving the information needed to recognize a singular direction.
The cusp examples show how the recovery operation changes.

## Plate plan and source check

The reference manuscript in `papers/cubic-theta-notes/` is unchanged from
the editorial baseline `783dec2e5`. The companion covers the reconstruction
arguments. The later arithmetic, rigidity and finite calculations are
outside this guide. The provisional status is explicit.

| Plate | Inference and transition | Public passage |
|---|---|---|
| Cover and 1 | Shrink the sphere. Its double-pole period still locates the node. How does the ray act on theta? | nodal.tex 49–184 |
| 2 | Cross out the positive powers. Both remaining signs give the same second derivative. The jet comparison uses the residue frame and one-node test. | nodal.tex 268–356 |
| 3 | Divide off two intersections. The whole-line case recovers the canonical curve. Stable Torelli and the cut bound identify the pointed cubic. | nodal.tex 49–74, 381–434 |
| 4 | Compare the divisors with their pullbacks. The heat equation leaves the independent smoothings free. Which characteristic works? | nodal.tex 227–265, 358–378 |
| 5 | Pair opposite corners. The rank-four test with the ruling and parity arguments recognizes the characteristic. | nodal.tex 436–596 |
| 6 | Exclude a bridge by projection. Properness and the stabilizer argument address the other branches and descent. | nodal.tex 598–796 |
| 7 | Intersect a ruling three times. The vertex derivative of the quartic gives the section. | one.tex 9–64, 281–351 |
| 8 | Merge two contacts. The ratios in the cyclic basis explain why the ramified parameter is retained. | two.tex 11–79, 87–153, 402–453, 501–590 |

## Review and disposition

Sol supplied the initial TeX in `dd9b3fb10`. A fresh Astra referee read
the guide against the public manuscript during layout refinement.
The referee inferred the intended reader, reconstruction question, marked
and unmarked mechanisms, cusp scope and exclusions. Recommendation was
minor revision. This review concerns the companion alone. Independent
verification of the underlying provisional arguments remains open.

The integrating editor resolved the following issues in `f9d13021c40c7d651b499a222d304e678d3b2a12`.

- Defined the Milnor level, ambient space and complement. Separated the
  distinguished characteristic from an arbitrary candidate. Included
  invariance under every individual translation and the gradient condition.
- Restored the unit and coordinate qualification in the ruling test.
  Checked the reduced-germ emphasis in the typeset sixth plate and removed
  an ambiguous midpoint marker on the single bridge.
- Distinguished the height rings from the cubic section. Connected the
  analytic pairings to the discriminant via their eigenlines and specified
  one ramified point at collision. Kept the general smooth count separate.
- Preserved the three-case projection and vertex calculation. Added an
  explicit provisional cover and the scope in the README. The additional
  prose is the new companion and its accessible captions. Manuscript growth
  is zero.

## Production record

Checked the cover and all eight plates in colour, grayscale and sequence,
including diagrams, typography, numbering, link targets and page order.
The two PDF builds, finite checks and nine PNG comparisons passed
`make check`. The README contains nine linked images in order. The
disclosure matches `skewness-k3` and the original mandatory README blocks
are unchanged. The tracked certificate inputs are present. Export audit
reported zero findings. The change adds a complete guide to an existing
deposit. The proposed local content tag is `v0.2.0`.

## Second pass and local delivery

After seeing the brief, the referee found that the opening understated
the whole-germ result and the last figure left the exchange implicit.
The final cover states the scope. Plate 8 holds a bitangent fixed for
two assignments, then merges the contacts. The text explains finiteness
and generic invertibility and separates the GIT argument. Only the cover
and last image changed. Both were inspected again in colour and grayscale.

- Source `bc4db4553ccaebd96a9e8d8200c94fcefba4e19c` passed the affected
  `make visual` after the full source gate above. Export audit was clean.
- Local mirror `6c301400a67ebe05e0a359d81526133f3501e0c4` passed
  `make check` from a clean tree and remained clean. Verified lightweight
  tag `v0.2.0`. Remote publication remains with Tavis.
- Exporter verification matched all 81 tracked files, content SHA-256
  `c62dad0babfd845ae5492f52d3f9a9ab03f25a9723cd640f5fac560f39e8871f`.
  Compared both PDFs, the disclosure, changed sources and all nine images
  byte for byte with the authority. Guide PDF SHA-256
  `fb2aead4f72e0459386b7efa9e35dd7fad85e3dfd2724b4afb83d1d023b963b8`.
