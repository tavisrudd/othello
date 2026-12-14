# Reading and checking the proof

The main theorem has two inputs. The obstruction comes from the
affine action on the wild constituents in each inertia space.
The construction consists of a field extension, a diagonal subgroup
obtained from a trace lattice, and a finite exclusion argument.
All three steps are in the text. The supercuspidal corollary also
uses the two results listed in imported-sources.json. The other
references describe related work.

Run `make check` from the paper directory to compare the twelve
labelled statements with claim-map.json and check the source
annotations. Each row records the normalized statement digest,
its direct dependencies among the statements, any specialized
imports and the absence of formal coverage. In dependency-graph.dot
a dashed edge points to a result used and a dotted edge to an
import. The detached proof is that of the main criterion. The
proofs use no computational evidence, so evidence.json is empty.

The check covers the title, the full abstract against the README,
and both copies of the disclosure. It does not check the proofs,
the correctness of citations or arguments in running prose.

Use `make manuscript` to build the paper. Run `make release-check`
to repeat the source checks and compare a clean build with the
included PDF. The Nix development shell pins XeLaTeX, BibTeX and
latexmk. The build uses a fixed source date and a temporary directory.
