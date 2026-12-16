# Selected claim audit

Selected claim lem:clique · complete · 6 declarations.

The vertices have four natural-valued ranks. Wins are strict. A good balanced edge has two wins in each direction and every outsider beats both endpoints somewhere.

Maximize the sum over four mutually compatible representatives. Replacing a single slot proves that each representative attains its maximum. Common neighbors yield intersecting pairs with empty core. Their supports are triangles. Equal triangles would force each edge to have opposite colors under the strict comparison of the two neighbors. The contradiction needs no adjacency between them. Count four indexed sets of nonneighbors even if representatives repeat. The star illustrates why an empty core is required.

The count uses 4Δ directly and bypasses the intermediate bound |K|Δ. The reduction in lem:balance, deletion induction, construction and Betti application lie outside this comparison.

Run from the Lean package.

~~~sh
python3 -B verification/review_claim.py lem:clique --types
~~~

This selected comparison uses the existing TeX label and its adjacent
proof. It leaves the manuscript unchanged. The hashes bind normalized
statement, proof, preceding context in main.tex, public headers,
definition bodies and printed types. The type snapshots come from this
solution. The graph records manuscript dependencies in scope. After
reviewing any changed correspondence, use the reader's --refresh flag
to record digests. Run make formal for source checks and drift tests,
then make formal-audit with AXIOM_LOG from the guarded build.
