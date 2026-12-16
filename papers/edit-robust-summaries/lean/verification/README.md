# Selected claim audit

Selected claim prop:states · complete · 18 declarations.

A score function on a finite partially ordered set takes natural values. The product grid is a special case. A query is recorded by whether its maximum reaches t for each positive integer t. The top table is represented by threshold counts capped at k+1, as in the proof.

Among the first k+1 distinct threshold witnesses in a linear extension, each has at most k earlier predecessors. Alternatively a minimal lost witness has more than k retained predecessors. This preserves the capped counts and all batch tests. At a minimal difference of visible scores, delete the shared predecessors reaching the higher score. That separates both the threshold query and the capped count. A batch can be implemented by writing once per cell.

The j-th largest padded score reaches t > 0 exactly when the capped count is at least j, for 1 ≤ j ≤ k+1. Lean uses this count representation directly. At t = 0 the count depends only on the cone size. The decoding of a padded list and the extraction of a maximum from positive thresholds are mathematical identifications in prose. Lean does not implement a sorting routine or prove the later counting and space bounds.

Run from the Lean package.

~~~sh
python3 -B verification/review_claim.py prop:states --types
~~~

This selected comparison uses the existing TeX label and its adjacent
proof. It leaves the manuscript unchanged. The hashes bind normalized
statement, proof, preceding context in main.tex, public headers,
definition bodies and printed types. The type snapshots come from this
solution. The graph records manuscript dependencies in scope. After
reviewing any changed correspondence, use the reader's --refresh flag
to record digests. Run make formal for source checks and drift tests,
then make formal-audit with AXIOM_LOG from the guarded build.
