# Selected claim audit

Selected claim lem:projection · complete · 8 declarations.

For each purchase i the coefficient space E i contains all coordinates of its basis columns. The block map W i takes these coefficients to the corresponding combination. The sum of these maps applied to the respective coordinates is the concatenated matrix.

Extend a prescribed tuple by zeros and subtract a survivor representation of its image. This gives one relation with the prescribed projection. Conversely, start with an arbitrary representation and subtract a relation agreeing on the lost coordinates. The result represents the same target using only survivors.

Coefficient spaces and block maps are given directly, so no matrix conversion algorithm is required. Empty and total loss and the single-block specialization are checked separately. The field-size estimate and optimization algorithm are outside this lemma.

Run from the Lean package.

~~~sh
python3 -B verification/review_claim.py lem:projection --types
~~~

This selected comparison uses the existing TeX label and its adjacent
proof. It leaves the manuscript unchanged. The hashes bind normalized
statement, proof, preceding context in main.tex, public headers,
definition bodies and printed types. The type snapshots come from this
solution. The graph records manuscript dependencies in scope. After
reviewing any changed correspondence, use the reader's --refresh flag
to record digests. Run make formal for source checks and drift tests,
then make formal-audit with AXIOM_LOG from the guarded build.
