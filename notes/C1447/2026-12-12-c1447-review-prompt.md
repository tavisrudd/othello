You are a fresh reviewer for card C1447 in the othello repository (/home/tavis/src/othello).
Read AGENTS.md first for repository rules. Do NOT edit, create, stage or commit any file; do not
change card state. Your only output is the review, returned as your final message.

Scope: review the FULL card C1447 as it stands. Read:
- notes/C1447/index.org (card: goal, stages, acceptance, stop conditions)
- notes/C1447/2026-12-12-c1447-stage2-report.md (stage 1 literature check and stage 2 results)
- notes/C1447/code/polar_h1.py, notes/C1447/code/sp6_intrinsic.py, notes/C1447/results/*
- the C1444 machinery they import: notes/C1444/code/collapse_allq.py (GF, Geo, delta, kappa,
  exterior checks), and, only as far as needed to understand Theorem C, Lemma P and the
  section 6.7 bridge, the C1444 report sections it cites (notes/C1444/, find the report; read
  bounded sections, not whole archives) and notes/C1444/2026-12-12-lemma-p-elementary-proof.md.

Questions to answer:
1. Correctness of the stage-2 computations: are the embedding and intrinsic complexes coded as the
   report describes? Are the certificates (exact ranks, the seeded projection lower bound vs exact
   upper bound at q=3) sound? Re-run cheap rows if useful:
   uv run --no-project --with python-flint==0.9.0 --with numpy python notes/C1447/code/<script> <args>
   (q=2 rows are cheap; skip anything that takes more than a few minutes).
2. The diagnosis: is it right that the q=3 intrinsic complex is degenerate (C_int = 0, no
   arithmetic class) because Teichmueller lifts of orthogonal vectors are not orthogonal over W_2,
   so the total-isotropy condition picks up a non-bilinear "form carry" omega_1? Check the displayed
   condition p^{-1} omega^(z^, z'^) + omega(z, g(z')) + omega(g(z), z') = 0 (signs, which terms,
   whether defects should be measured in L^perp/L or V/L). Is the claim that q=2 passed only through
   a characteristic-2 degeneration plausible, and how would one check it?
3. The proposed next step (redefine the complex as pairs (d, omega_1) with total isotropy,
   form-carry integrability indexed by points, and exterior checks on totally isotropic planes;
   coboundaries (delta h, Phi_h + bilinear)): is it the right complex? Is anything missing, e.g.
   the gauge freedom in omega_1 (bilinear changes of the form), the choice "lines of z''^perp" vs
   "all of V", whether the form deformation should be alternating, the orthogonal-type analogue
   (quadratic form carry, char 2)? Does the Sp_6(W_2(F_q)) class give a valid validation test,
   and how should it be constructed concretely?
4. Is the card's overall conjecture (rank >= 3 Moufang buildings: every first-order thickening is
   arithmetic, giving dim H^2(G(F_q), adjoint) = 1) consistent with known H^2 computations
   (e.g. the UGA VIGRE paper arXiv:1110.0228, small-p exceptions)? Flag any known counterexample
   or exceptional small-q behaviour that should change the plan.
5. Is the stage-1 literature check adequate for its stated (non-novelty) purpose?

Output format: a structured review with sections Summary, Correctness findings (each with
severity: blocking / important / minor, file:line where applicable, and a concrete failure
scenario), Assessment of the diagnosis, Assessment of the proposed complex (with a concrete
recommended definition if you would change it), Plan risks, and Recommended next actions in order.
Be concrete; mark anything you did not verify as unverified.
