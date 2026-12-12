You are a fresh, adversarial referee. Repository: /home/tavis/src/othello. Read AGENTS.md first.
Do NOT edit, create, stage or commit any file and do not change card state. Your final message is
your full deliverable.

Object under review: notes/C1447/2026-12-12-c1447-symplectic-rigidity-proof.md, a proof candidate
for: for n >= 3 and every prime power q, the embedded form-carry complex of W(2n-1, q) satisfies
Z = B + k f_Sp (p odd) and Z = B + k f_Sp + k R (p = 2), with direct sums.

Context you may consult (bounded reads only): the definitions in
notes/C1447/2026-12-12-c1447-formcarry-report.md §1, the code notes/C1447/code/formcarry_h1.py
(equations() and the class definitions), and the two imported C1444 results it cites:
Theorem C and the kernel statement ker(delta) = pgl_r in
notes/C1444/2026-12-11-c1444-deformation-ceiling.md (search for "Theorem C (all" and
"Lemma B"), notes/C1444/2026-12-12-lemma-p-elementary-proof.md, and C1444's conventions in
notes/C1444/code/collapse_allq.py (delta, kappa, exterior checks). Do not read the earlier
reviews; form your own view.

Task: try hard to break the proof. Check every step, in particular:
1. Lemma 1 (scalar lemma), both characteristics, including perfectness and the cross-plane identity.
2. The double-difference identity (DD), signs, domain conditions, and diagonal pairs.
3. Lemma 2 and the application of Lemma 1 on L^perp (dimension, nondegeneracy, choice of r).
4. The p = 2 constant: the relation c_{x,y} sqrt(omega(u,v)) = c_{u,v} sqrt(omega(x,y)), basis
   independence, and the transvection connectivity argument at n = 3.
5. Step 4: is the derived word d genuinely in C1444's ker(ext_r) with C1444's exact conventions
   (normalized third points, lambda, c, signs, word spaces Q(L; V/L), the annihilator checks)?
   Are Theorem C's hypotheses met exactly? Are the derived words of Phi_h (= delta h) and f_Sp
   (= -kappa) right on all lines?
6. Step 5: zero word => f'' alternating bilinear; the role of the diagonal convention; the
   import ker(delta) = pgl_r for r = 2n (is it actually proved in C1444 for general r? if not,
   supply a proof or flag it); "every alternating form is Phi_{A'}" in characteristic 2.
7. Independence (detector D, kappa not in C) and the orthogonal-model identity f_O = f_Sp + R + Phi_h.
8. Equivalence of the proof's definition of Z with the computed complex (code equations()).
9. Whether the theorem statement is well-posed (vector-level vs point-level heights, k-linearity).
Where cheap, verify claims numerically (q = 2 runs take seconds:
uv run --no-project --with python-flint==0.9.0 --with numpy python -I <script>), writing any
scratch scripts only under /tmp.

Output a journal-style referee report: summary of the claim, verdict per step (correct / gap /
error, with a concrete counterexample or missing argument for each non-correct item), severity
(blocking / important / minor), suggested repairs, and an overall recommendation (proof accepted,
accepted after minor repairs, or not accepted). Mark anything you did not verify.
