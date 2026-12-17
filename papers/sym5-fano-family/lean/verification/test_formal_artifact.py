#!/usr/bin/env python3
"""In-memory negative controls. No command here invokes Lean or changes a source."""

from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import check_formal_artifact as audit
import review_claim
import refresh_claim_digests


class Correspondence(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(audit.CLAIMS.read_text())
        (self.restriction, self.translations, self.separation, self.joint,
         self.integral_image, self.lift, self.relative_index, self.power_quotient,
         self.denominators, self.division, self.degree, self.control,
         self.stabilizer, self.continuous_division, self.realization, self.sharp,
         self.multiplier, self.combination, self.witness, self.exact_lattice,
         self.elementary_divisors, self.adapted_basis, self.basis_transport, self.transport,
         self.global_classes, self.kernel_test, self.saturation,
         self.plane, self.plane_classes, self.field_restriction, self.overlattice,
         self.minus_power, self.tate_image, self.fifth_action, self.tate_lift,
         self.product_difference, self.full_chain, self.chain_action,
         self.quintic, self.quintic_action, self.quintic_degree,
         self.quintic_inertia, self.affine_inertia, self.four_inertia,
         self.fricke_count, self.fricke_ratio, self.fricke_sign, self.fricke_box,
         self.fricke_sample, self.central_proportion) = (
            audit.reviewer_sources(self.data))

    def check(self, edits=None, *, log=None, error=None):
        read = Path.read_text
        replacements = dict(edits or {})
        args = ["--source-only"]
        if log is not None:
            path = audit.ROOT / "simulated-output"
            replacements[path] = log
            args = ["--axiom-log", str(path)]

        def substitute(path, *a, **kw):
            return replacements[path] if path in replacements else read(path, *a, **kw)

        out, err = StringIO(), StringIO()
        with patch.object(Path, "read_text", substitute), redirect_stdout(out), redirect_stderr(err):
            if error:
                with self.assertRaises(SystemExit):
                    audit.main(args)
                self.assertIn(error, err.getvalue())
            else:
                audit.main(args)
                self.assertIn("PASS", out.getvalue())

    def reject(self, path, before, after, error):
        text = path.read_text()
        self.assertIn(before, text)
        self.check({path: text.replace(before, after, 1)}, error=error)

    def test_central_passage(self):
        self.reject(audit.MANUSCRIPT, r"Both heights are at most \(108rX\)",
                    r"Both heights are at most \(54rX\)", "passage_digest")
        self.reject(audit.MANUSCRIPT, r"cX^2-|B|", r"cX^2-2|B|", "passage_digest")
        self.reject(audit.MANUSCRIPT, "Fricke pairs are disjoint", "Fricke pairs may overlap",
                    "passage_digest")
        self.reject(audit.MANUSCRIPT, r"W(27)\mu(x)\mu(y)", r"W(27)\mu(x)", "context_digest")
        self.reject(audit.MANUSCRIPT, "Each carries a nonzero rational Selmer class at 29.",
                    "One class.", "ambiguous passage")

    def test_central_hypotheses(self):
        cases = [
            (self.fricke_count, "2 * bad.card + 2 * out.card", "bad.card + out.card"),
            (self.fricke_ratio, "p ∣ m*t ↔ m = p", "p ∣ m*t ↔ m = r"),
            (self.fricke_sign, "w * μ t * μ y = 1 then r", "w * μ t * μ y = 1 then p"),
            (self.fricke_box, "108*r*X", "54*r*X"),
            (self.fricke_sample, "W (reverse z) = 1", "W (reverse z) = -1"),
            (self.central_proportion, "∧ double z ∧ nonzero z", "∧ double z"),
            (self.central_proportion, "reverse z ∉ bad → nonzero z", "nonzero z"),
            (self.fricke_sample, "parameter W r p i ≠ reverse", "parameter W r p i = reverse"),
            (self.central_proportion, "s.card ≤ bad.card + out.card", "s.card ≤ out.card"),
            (self.central_proportion, "C*H^2 ≤ out.card", "C*H ≤ out.card"),
        ]
        for path, before, after in cases:
            with self.subTest(before=before):
                self.reject(path, before, after, "terminal_digest changed for thm:central-proportion")

    def test_checked_sources(self):
        self.check()
        for row in self.data["claims"]:
            view = review_claim.render(audit.passage_key(row), True)
            self.assertIn(f"Manuscript label  {row['manuscript_label']}", view)
            for key in ("statement_digest", "passage_digest", "lean_conclusion", "proof_route"):
                self.assertIn(row[key], view)
            for name in row["declarations"]:
                self.assertIn(name, view)
                self.assertIn(audit.expected_types()[name], view)
            self.assertEqual(view.count("Recorded axioms  "), len(row["declarations"]))

    def test_manuscript(self):
        self.reject(audit.MANUSCRIPT, r"\label{thm:cofinite}", r"\label{other}", "theorem thm:cofinite")
        self.reject(audit.MANUSCRIPT, r"s^6\mid[K:\Q]", r"s^5\mid[K:\Q]", "statement_digest")
        self.reject(audit.MANUSCRIPT, "geometric elliptic monodromy", "another action", "passage_digest")
        self.reject(audit.MANUSCRIPT, r"\emph{full} Tate module", "residual module", "passage_digest")
        self.reject(audit.MANUSCRIPT, "a nonzero scalar combination of the two projections",
                    "some combination", "passage_digest")
        self.reject(audit.MANUSCRIPT, r"\emph{The two classes.}", "Moved", "ambiguous passage")

    def test_full_tate_passage(self):
        key = "thm:division-degree"
        _, proof, _, _, context = audit.passage(key)
        start = r"Write \(T=T_{u,\ell}\)"
        self.assertTrue(proof.startswith(start))
        self.assertTrue(proof.endswith("contradicting the divisibility just proved."))
        self.assertFalse(context.strip())
        self.reject(audit.MANUSCRIPT, start, "Changed notation", "ambiguous passage")
        self.reject(audit.MANUSCRIPT, start, "Assume a lift. " + start, "context_digest changed for " + key)
        self.reject(audit.MANUSCRIPT, r"has \(\ell^n\)-th powers", r"has \(\ell\)-th powers",
                    "passage_digest changed for " + key)
        self.reject(audit.MANUSCRIPT, "and the image is closed.", "and the image is dense.",
                    "passage_digest changed for " + key)

    def test_minus_identity_at_all_depths(self):
        for path, before, after in [
                (self.minus_power, "Matrix (Fin 2) (Fin 2) ℤ_[p]", "Matrix (Fin 2) (Fin 2) (ZMod p)"),
                (self.minus_power, "PadicInt.toZMod.mapMatrix X", "PadicInt.toZMod.mapMatrix 0"),
                (self.minus_power, "^ (k + 1 + 1) • B", "^ (k + 1) • B"),
                (self.minus_power, "-(X ^ (p ^ n))", "X ^ (p ^ n)"),
                (self.minus_power, "(hp : 2 < p)", "(hp : 2 ≤ p)"),
                (self.tate_image, "∀ n : ℕ, ∃ A", "∃ n : ℕ, ∃ A"),
                (self.tate_image, "∃ g, reduce (q g).val = -1", "∃ g, (q g).val = -1"),
                (self.tate_image, "∃ z, (q z).val = -1", "∃ z, reduce (q z).val = -1"),
                (self.tate_image, "Commute (q z) (q g)", "Commute (q z) (q z)")]:
            with self.subTest(term=before):
                self.reject(path, before, after, "terminal_digest changed for thm:division-degree")

    def test_twisted_action_and_residual_input(self):
        for path, before, after in [
                (self.fifth_action, "Fin 5 => Fin 2", "Fin 4 => Fin 2"),
                (self.fifth_action, "D.det ^ 2 •", "D.det ^ 3 •"),
                (self.fifth_action, "L w = -w", "L w = w"),
                (self.tate_lift, "∃ g, reduce (q g).val = -1", "∃ g, (q g).val = -1"),
                (self.tate_lift, "Set.range aT) = ⊤", "Set.range aT) ≤ ⊤"),
                (self.tate_lift, "Set.range aA) = ⊤", "Set.range aA) ≤ ⊤"),
                (self.tate_lift, "Compatible aT (q g).val", "Compatible aT 1"),
                (self.tate_lift, "Compatible aA (reduce (q g).val)", "Compatible aA 1"),
                (self.tate_lift, "∀ n ∈ q.ker", "∀ n ∈ (⊥ : Subgroup _)"),
                (self.tate_lift, "Conclusion j hj b c M", "Conclusion j hj b c (lattice j hj b c)")]:
            with self.subTest(term=before):
                self.reject(path, before, after, "terminal_digest changed for thm:division-degree")

    def test_quintic_chain(self):
        for path, before, after in [
                (self.product_difference, "(d.factorial : K)", "(d : K)"),
                (self.product_difference, "(L - 1) ^ n", "(L + 1) ^ n"),
                (self.full_chain, "finrank K (LinearMap.ker N) = 1", "finrank K (LinearMap.ker N) ≤ 1"),
                (self.full_chain, "∀ x, (N ^ (d + 1)) x = 0", "(N ^ (d + 1)) v = 0"),
                (self.chain_action, "ρ w ((N ^ d) v) = c • v", "ρ w v = c • v"),
                (self.quintic, "!![1, 1; 0, 1]", "!![1, 0; 1, 1]"),
                (self.quintic, "!![0, -1; 1, 0]", "!![0, 1; 1, 0]"),
                (self.quintic, "weyl K * weyl K = -1", "weyl K * weyl K = 1"),
                (self.quintic, "(Nat.factorial 5 : K)", "(Nat.factorial 4 : K)"),
                (self.quintic, "(L - 1) ^ (6 : ℕ)", "(L - 1) ^ (7 : ℕ)"),
                (self.quintic_action, "Representation.IsIrreducible ρ ∧", "True ∧"),
                (self.quintic_action, "Set.range a) = ⊤", "Set.range a) ≤ ⊤"),
                (self.quintic_action, "∀ x, ρ u x = x →", "∃ x, ρ u x = x →")]:
            with self.subTest(term=before):
                self.reject(path, before, after, "terminal_digest changed for thm:division-degree")

    def test_quintic_degree_hypotheses(self):
        signature = audit.source_signatures((self.quintic_degree,))["QuinticDegree.of_quintic"]
        for term in ("IsIrreducible", "Set.range aA", "hline", "hminus", "finrank (ZMod p) A"):
            self.assertNotIn(term, signature)
        for before, after in [
                ("Module.finrank (ZMod p) W = d", "Module.finrank (ZMod p) W ≤ d"),
                ("7 ≤ p", "5 ≤ p"),
                ("reduce (q u).val = upper", "reduce (q u).val = weyl"),
                ("reduce (q w).val = weyl", "reduce (q w).val = upper"),
                ("aA (fun _ => ![0, 1]) ≠ 0", "aA (fun _ => ![1, 0]) ≠ 0"),
                ("Set.range aT) = ⊤", "Set.range aT) ≤ ⊤"),
                ("Compatible aA (reduce (q g).val)", "Compatible aA 1"),
                ("∀ n ∈ q.ker", "∀ n ∈ (⊥ : Subgroup _)"),
                ("Conclusion j hj b c M", "Conclusion j hj b c (lattice j hj b c)")]:
            with self.subTest(term=before):
                self.reject(self.quintic_degree, before, after, "terminal_digest changed for thm:division-degree")

    def test_distinct_passages_on_same_theorem(self):
        first, _, third, fourth, fifth = self.data["claims"]
        self.assertEqual(audit.passage_key(fifth), "thm:central-proportion")
        self.assertEqual(first["statement_digest"], fourth["statement_digest"])
        for field in ("context_digest", "passage_digest", "terminal_digest"):
            self.assertEqual(len({r[field] for r in (first, third, fourth)}), 3)
        self.assertEqual(first["statement_digest"], third["statement_digest"])
        for field in ("context_digest", "passage_digest", "terminal_digest"):
            self.assertNotEqual(first[field], third[field])
        key = "thm:cofinite/saturation"
        self.assertEqual(audit.passage_key(third), key)
        text = audit.passage(key)[1]
        self.assertTrue(text.startswith("There are no residual invariants"))
        self.assertTrue(" ".join(text.split()).endswith("nonzero residual relation."))
        self.reject(audit.MANUSCRIPT, "gives saturation, since", "fails saturation, since",
                    "passage_digest changed for " + key)
        self.reject(audit.MANUSCRIPT, "Discarding their finitely many images", "Retaining all fibres",
                    "context_digest changed for " + key)
        source = audit.MANUSCRIPT.read_text()
        self.assertIn("relation. The local conditions", source)
        self.check({audit.MANUSCRIPT: source.replace("relation. The local conditions",
                                                   "relation. Changed local conditions", 1)})

    def test_single_passage_selection(self):
        for key in ("thm:cofinite", "thm:cofinite/saturation", "thm:cofinite/inertia", "thm:central-proportion"):
            with self.subTest(key=key), patch("sys.argv", ["refresh_claim_digests.py", key]), \
                    patch.object(audit, "digests", return_value={"passage_digest": "mocked"}) as digest, \
                    patch.object(Path, "write_text") as write:
                refresh_claim_digests.main()
                digest.assert_called_once()
                self.assertEqual(audit.passage_key(digest.call_args.args[0]), key)
                rows = json.loads(write.call_args.args[0])["claims"]
                for row, original in zip(rows, self.data["claims"], strict=True):
                    if audit.passage_key(row) == key:
                        self.assertEqual(row["passage_digest"], "mocked")
                    else:
                        self.assertEqual(row, original)

    def test_inertia_passage(self):
        key = "thm:cofinite/inertia"
        row = self.data["claims"][3]
        self.assertEqual(audit.passage_key(row), key)
        proof = audit.passage(key)[1]
        self.assertTrue(proof.startswith(r"On the \(d=\ell^6\) affine points"))
        self.assertTrue(proof.endswith(r"even when \(\ell=7\)."))
        self.reject(audit.MANUSCRIPT, r"\label{lem:four-inertia}", r"\label{other}", "lem:four-inertia")
        # The same text also enters the saturation context. Isolate this row.
        source = audit.MANUSCRIPT.read_text()
        changed = source.replace("each of the four inertia generators", "one inertia generator", 1)
        signatures = audit.terminal_signatures(audit.reviewer_sources(self.data))
        with patch.object(Path, "read_text", return_value=changed):
            self.assertNotEqual(audit.digests(row, signatures)["passage_digest"], row["passage_digest"])

    def test_inertia_registration(self):
        for field, value, error in [
                ("coverage", "complete", "proof fragment"), ("uses", [], "proof dependencies"),
                ("passage_key", "thm:cofinite", "passage selector"),
                ("manuscript_label", "thm:division-degree", "passage selector"),
                ("declarations", self.data["claims"][3]["declarations"][:-1], "terminal assignment")]:
            with self.subTest(field=field):
                data = json.loads(audit.CLAIMS.read_text())
                data["claims"][3][field] = value
                self.check({audit.CLAIMS: json.dumps(data)}, error=error)

    def test_inertia_hypotheses(self):
        for path, before, after in [
                (self.quintic_inertia, "7 ≤ p", "7 < p"),
                (self.affine_inertia, "L ≠ 1", "L = 1"),
                (self.affine_inertia, "Nat.card {x : V // L x + b = x}", "Nat.card {x : V // L x = x}"),
                (self.four_inertia, "∀ i, a i", "∃ i, a i"),
                (self.four_inertia, "∀ i, FifthAction.Compatible", "∃ i, FifthAction.Compatible"),
                (self.four_inertia, "∀ i : Fin 4", "∃ i : Fin 4"),
                (self.four_inertia, "Nat.card V = p ^ 6", "Nat.card V ≤ p ^ 6"),
                (self.four_inertia, "L i x + b i) = p", "L i x + b i) ≤ p")]:
            with self.subTest(before=before):
                self.reject(path, before, after, "terminal_digest changed for thm:cofinite/inertia")

    def test_saturation_registration(self):
        for field, value, error in [
                ("coverage", "complete", "proof fragment"), ("uses", ["thm:cofinite"], "proof dependencies"),
                ("passage_key", "thm:cofinite", "passage selector"),
                ("manuscript_label", "thm:division-degree", "passage selector"),
                ("declarations", self.data["claims"][0]["declarations"], "terminal assignment")]:
            with self.subTest(field=field):
                data = json.loads(audit.CLAIMS.read_text())
                data["claims"][2][field] = value
                self.check({audit.CLAIMS: json.dumps(data)}, error=error)
        for part in ("GlobalClasses", "KernelTest", "Saturation"):
            with self.subTest(part=part):
                data = json.loads(audit.CLAIMS.read_text())
                names = data["claims"][2]["declarations"]
                names.remove(next(n for n in names if f".{part}." in n))
                self.check({audit.CLAIMS: json.dumps(data)}, error="terminal assignment")

    def test_integral_image_and_coordinate_tests(self):
        for before, after in [
                ("H1 T →+ H1 V", "H1 T → H1 V"),
                ("x ∈ (onH1 j hj).range ↔", "x ∈ (onH1 j hj).range →")]:
            with self.subTest(image=before):
                self.reject(self.global_classes, before, after, "terminal_digest changed for thm:cofinite/saturation")
        for before, after in [
                ("∀ x y : T, ∃ g ∈ C", "∃ g ∈ C, ∀ x y : T"),
                ("Function.Injective j", "Function.Surjective j"),
                ("‖α‖ ≤ 1 ∧ ‖β‖ ≤ 1", "‖α‖ ≤ 1 ∨ ‖β‖ ≤ 1")]:
            with self.subTest(test=before):
                self.reject(self.kernel_test, before, after, "terminal_digest changed for thm:cofinite/saturation")

    def test_saturation_equality_and_witnesses(self):
        for before, after in [
                ("LinearIndependent ℚ_[p] ![X, Y]", "X ≠ Y"),
                ("((onH1 j hj).range : Set (H1 V)) =", "((onH1 j hj).range : Set (H1 V)) ⊆"),
                ("Submodule.span ℤ_[p]", "Submodule.span ℚ_[p]"),
                ("Continuous u ∧", "True ∧"),
                ("LinearIndependent (ZMod p) ![H1π A s, H1π A t]", "H1π A s ≠ H1π A t"),
                ("e (Submodule.Quotient.mk (c n)) = t n", "e (Submodule.Quotient.mk (b n)) = t n")]:
            with self.subTest(test=before):
                self.reject(self.saturation, before, after, "terminal_digest changed for thm:cofinite/saturation")

    def test_actual_plane_and_lattice(self):
        for path, before, after in [
                (self.plane, "((E i : M) : A) = X i", "((E i : M) : A) = X 0"),
                (self.plane, "(M : Set A) ⊆", "(M : Set A) ⊇"),
                (self.plane, "s • (w 1 : A) ∈ M ↔", "s • (w 1 : A) ∈ M →"),
                (self.plane_classes, "Submodule.span ℤ_[p]", "Submodule.span ℚ_[p]"),
                (self.plane_classes, "Submodule.span ℚ_[p]", "Submodule.span ℤ_[p]"),
                (self.plane_classes, "family E b c n", "family E b c 0"),
                (self.plane_classes, "= ((n : M) : H1 V)", "= 0")]:
            with self.subTest(term=before):
                self.reject(path, before, after, "terminal_digest changed for thm:division-degree")

    def test_restriction_and_continuity(self):
        for before, after in [
                ("groupCohomology.map (A := V) H.subtype", "groupCohomology.map (A := V) (MonoidHom.id G)"),
                ("res H V x ∈ (onH1", "res H V 0 ∈ (onH1"),
                ("(restrict H b))", "(restrict H 0))"),
                ("^ a)⁻¹ • rationalClass", "^ a) • rationalClass"),
                ("Combination.Integral H j hj b c α β", "Combination.Integral H j hj b c β α"),
                ("Continuous (fun g : H => (u g : T))", "True"),
                ("res H V x = H1π", "res H V 0 = H1π")]:
            with self.subTest(term=before):
                self.reject(self.field_restriction, before, after, "terminal_digest changed for thm:division-degree")

    def test_single_field_and_all_competitors(self):
        for before, after in [
                ("(M : Set (H1 V)) ⊆ plane", "(M : Set (H1 V)) ⊇ plane"),
                ("∃ K : IntermediateField ℚ Ω", "∀ K : IntermediateField ℚ Ω"),
                ("FiniteDimensional ℚ K ∧", "True ∧"),
                ("Module.finrank ℚ K = Nat.card", "Module.finrank ℚ K ≤ Nat.card"),
                ("Nat.card (M ⧸ (lattice j hj b c).submoduleOf M) ^ 6 ∧", "Nat.card M ^ 6 ∧"),
                ("∀ x : H1 V, x ∈ plane j hj b c →", "∀ x : H1 V, x ∈ M →"),
                ("IntegralAt K.fixingSubgroup j hj x ↔ x ∈ M", "IntegralAt K.fixingSubgroup j hj x → x ∈ M"),
                ("x ∈ M → ContinuousAt K.fixingSubgroup", "x ∈ M → IntegralAt K.fixingSubgroup"),
                ("∀ L : IntermediateField ℚ Ω", "∃ L : IntermediateField ℚ Ω"),
                ("∀ x : H1 V, x ∈ M → IntegralAt L.fixingSubgroup", "∀ x : H1 V, x ∈ M → ContinuousAt L.fixingSubgroup"),
                ("^ 6 ∣ Module.finrank ℚ L", "^ 5 ∣ Module.finrank ℚ L"),
                ("^ 6 ∣ Module.finrank ℚ L", "^ 6 ≤ Module.finrank ℚ L")]:
            with self.subTest(term=before):
                self.reject(self.overlattice, before, after, "terminal_digest changed for thm:division-degree")

    def test_overlattice_inputs(self):
        signatures = audit.source_signatures((self.overlattice,))
        self.assertNotIn("LinearIndependent", signatures["Overlattice.of_joint"])
        self.assertEqual(signatures["Overlattice.of_independent"].count("LinearIndependent"), 1)
        head, body = self.overlattice.read_text().split("theorem of_independent")
        for before, after in [
                ("(h : lattice j hj b c ≤ M)", "(h : lattice j hj b c = M)"),
                ("[Finite (M ⧸ (lattice j hj b c).submoduleOf M)]", "[Finite M]"),
                ("Conclusion j hj b c M", "Conclusion j hj b c (lattice j hj b c)")]:
            with self.subTest(term=before):
                self.assertIn(before, body)
                text = head + "theorem of_independent" + body.replace(before, after, 1)
                self.check({self.overlattice: text}, error="terminal_digest changed for thm:division-degree")

    def test_scope(self):
        for field, value, error in [
                ("coverage", "complete", "proof fragment"), ("declarations", [], "terminal assignment"),
                ("uses", [], "proof dependencies"), ("proof_route", "", "proof_route"),
                ("lean_conclusion", None, "lean_conclusion")]:
            with self.subTest(field=field):
                data = json.loads(audit.CLAIMS.read_text())
                data["claims"][0][field] = value
                self.check({audit.CLAIMS: json.dumps(data)}, error=error)
        self.check({audit.GRAPH: ""}, error="stale dependency graph")
        self.check({audit.VERIFICATION_README: ""}, error="missing coverage snapshot")

    def test_joint_registration(self):
        data = json.loads(audit.CLAIMS.read_text())
        data["claims"][1]["coverage"] = "complete"
        self.check({audit.CLAIMS: json.dumps(data)}, error="proof fragment")
        for part in ("Joint", "Separation", "IntegralImage", "Lift",
                     "RelativeIndex", "PowerQuotient", "Denominators", "Division", "Degree", "IndexExample",
                     "Stabilizer", "ContinuousDivision", "Realization", "Sharp",
                     "Multiplier", "Combination", "Witness", "ExactLattice",
                     "ElementaryDivisors", "AdaptedBasis", "BasisTransport", "Transport",
                     "Plane", "PlaneClasses", "FieldRestriction", "Overlattice",
                     "MinusPower", "TateImage", "FifthAction", "TateLift",
                     "ProductDifference", "FullChain", "ChainAction", "Quintic",
                     "QuinticAction", "QuinticDegree"):
            with self.subTest(module=part):
                data = json.loads(audit.CLAIMS.read_text())
                first, second = data["claims"][:2]
                names = second["declarations"]
                name = next(n for n in names if f".{part}." in n)
                names.remove(name)
                self.check({audit.CLAIMS: json.dumps(data)}, error="terminal assignment")
                first["declarations"].append(name)
                self.check({audit.CLAIMS: json.dumps(data)}, error="terminal assignment")
                types = audit.expected_types()
                types[name] += " → False"
                self.check({audit.EXPECTED_TYPES: json.dumps(types)}, error="terminal_digest")
        self.check({self.joint: self.joint.read_text() + "\naxiom extra : True\n"},
                   error="forbidden project axiom")
        self.reject(self.separation, "/--", "/-", "non-doc comment")

    def test_joint_hypotheses(self):
        self.reject(self.joint, "![H1π A s, H1π A t]", "![H1π A t, H1π A t]", "terminal_digest")
        self.reject(self.joint, "∀ g x, L (A.ρ g x)", "∀ g x, L (A.ρ g 0)", "terminal_digest")
        self.reject(self.separation, "(hv : v ≠ 0)", "(hv : v = 0)", "terminal_digest")

    def test_integral_lift(self):
        for source in (self.integral_image, self.lift):
            with self.subTest(module=source.stem):
                self.reject(source, "/--", "/-", "non-doc comment")
                self.check({source: source.read_text() + "\naxiom assumed_lift : True\n"},
                           error="forbidden project axiom")
        # Omitting either half of the lift from the public imports fails.
        interface = audit.SOURCE_ROOT / "PaperInterface.lean"
        for module in ("Arithmetic.IntegralImage", "PaperFacing.Lift"):
            self.reject(interface, f"import {audit.NAMESPACE}.{module}", "",
                        "reviewer aggregator does not import")

    def test_lift_hypotheses(self):
        for before, after in [
                ("[T1Space Q]", "[T2Space Q]"),
                ("(hq : Continuous q)", "(hq : True)"),
                ("(hc : Continuous c)", "(hc : Continuous b)"),
                ("(he : ∀ n ∈ q.ker,", "(he : ∀ n,"),
                ("(Submodule.Quotient.mk (c n))", "(Submodule.Quotient.mk (b n))"),
                ("x - y = (p : ℤ_[p]) • z", "x - y = (p : ℤ_[p]) ^ 2 • z")]:
            with self.subTest(assumption=before):
                self.reject(self.lift, before, after, "terminal_digest")
        self.reject(self.integral_image, "[CompactSpace D]", "[T2Space D]", "terminal_digest")

    def test_denominators(self):
        for before, after in [
                ("∃ d : cocycles₁", "∀ d : cocycles₁"),
                ("∃ w : V, ∀ g ∈ H", "∀ w : V, ∀ g ∈ H"),
                ("(hinj : Function.Injective i)", "(hinj : True)"),
                ("(hspan : ∀ w : V, ∃ m : ℕ", "(hspan : ∃ w : V, ∃ m : ℕ")]:
            with self.subTest(hypothesis=before):
                self.reject(self.denominators, before, after, "terminal_digest")

    def test_field_passage_boundary(self):
        self.reject(audit.MANUSCRIPT, r"The translations from \(C\) act transitively.",
                    "The translations may have several orbits.", "passage_digest")
        self.reject(audit.MANUSCRIPT, "gives integral cocycles there.",
                    "gives rational cocycles there.", "passage_digest")
        self.reject(audit.MANUSCRIPT, "Any additional integral direction",
                    "One extra direction", "passage_digest")
        self.reject(audit.MANUSCRIPT, "a lattice of strictly larger",
                    "a lattice of equal", "passage_digest")
        self.reject(audit.MANUSCRIPT, "contradicting the divisibility just proved.",
                    "omitted conclusion.", "ambiguous passage")

    def test_adapted_basis(self):
        self.reject(audit.MANUSCRIPT, r"Choose a basis \(y_1,y_2\)",
                    "Choose two elements", "passage_digest")
        self.reject(audit.MANUSCRIPT, r"has basis \(\ell^{-a_i}y_i\)",
                    r"has basis \(\ell^{a_i}y_i\)", "passage_digest")
        for before, after in [
                ("[Module.IsTorsionFree ℤ_[p] M]", "[Module.Free ℤ_[p] M]"),
                ("[_root_.Finite (M ⧸ N)]", "[Module.Finite ℤ_[p] M]"),
                ("(y i : M) =", "(y 0 : M) ="),
                ("^ a i • z i", "^ a i • z 0"),
                ("p ^ (a 0 + a 1)", "p ^ (a 0 + a 0)")]:
            with self.subTest(adaptation=before):
                self.reject(self.elementary_divisors, before, after, "terminal_digest")
        self.reject(self.adapted_basis, "/--", "/-", "non-doc comment")
        for before, after in [
                ("Module.finrank ℤ_[p] T = 6", "Module.finrank ℤ_[p] T = 5"),
                ("^ a i • z i", "^ a 0 • z i"),
                ("Nat.card (M ⧸ N) = p ^ (a 0 + a 1)", "Nat.card (M ⧸ N) = p ^ (a 0 + a 0)"),
                ("^ a 1) T", "^ a 0) T"),
                ("Nat.card (M ⧸ N) ^ 6", "Nat.card (M ⧸ N) ^ 5")]:
            with self.subTest(target_order=before):
                self.reject(self.adapted_basis, before, after, "terminal_digest")

    def test_basis_transport(self):
        for before, after in [
                ("e.constr ℤ_[p] ![b, c]", "e.constr ℤ_[p] ![b, b]"),
                ("(L : N →ₗ[ℤ_[p]] T)", "(L : N →ₗ[ℤ_[p]] T) (hL : L = 0)"),
                ("∃ g ∈ C, ∀ n, family", "∀ n, ∃ g ∈ C, family"),
                ("family e b c n g = L n", "family e b c n g = L (e 0)"),
                ("family e b c (y 1) g = v", "family e b c (y 0) g = v"),
                ("Continuous (family e b c n)", "Continuous (family e b c (e 0))")]:
            with self.subTest(transport=before):
                self.reject(self.basis_transport, before, after, "terminal_digest")
        self.reject(self.transport, "/--", "/-", "non-doc comment")

    def test_realization_of_inclusion(self):
        for before, after in [
                ("w.equivFun m 1", "w.equivFun m 0"),
                ("β * (p : ℚ_[p]) ^ a 1", "β * (p : ℚ_[p]) ^ a 0"),
                ("Coordinates w a α β ↔ InLattice", "Coordinates w a α β → InLattice"),
                ("∀ α β : ℚ_[p]", "∃ α β : ℚ_[p]"),
                ("IntegralOver L.fixingSubgroup j hj (a 1) c", "IntegralOver L.fixingSubgroup j hj (a 0) c"),
                ("index ^ 6 ∣ Module.finrank ℚ L", "index ^ 5 ∣ Module.finrank ℚ L"),
                ("(hall : ∀ x y : T, ∃ g ∈ C", "(hall : ∀ x y : T, ∃ g ∈ (⊤ : Subgroup _)"),
                ("Realizes w a (Nat.card (M ⧸ N))", "Realizes w a 1")]:
            with self.subTest(realization=before):
                self.reject(self.transport, before, after, "terminal_digest")

    def test_original_independence(self):
        head, body = self.transport.read_text().split("theorem of_independent")
        signatures = audit.source_signatures((self.transport,))
        self.assertNotIn("LinearIndependent", signatures["Transport.of_joint"])
        self.assertEqual(signatures["Transport.of_independent"].count("LinearIndependent"), 1)
        for before, after in [
                ("(E : Module.Basis (Fin 2) ℤ_[p] N)", "(E : Module.Basis (Fin 2) ℤ_[p] M)"),
                ("(b n)) = s n", "(c n)) = s n"),
                ("![H1π A s, H1π A t]", "![H1π A t, H1π A t]"),
                ("family E b c (y 1)", "family E b c (E 1)")]:
            with self.subTest(original=before):
                self.assertIn(before, body)
                text = head + "theorem of_independent" + body.replace(before, after, 1)
                self.check({self.transport: text}, error="terminal_digest")

    def test_multiplier(self):
        self.reject(self.multiplier, "j (r • x) = (r : ℚ_[p]) • j x",
                    "j (r • x) = j x", "terminal_digest")
        self.reject(self.multiplier, "‖γ‖ ≤ 1", "‖γ‖ < 1", "terminal_digest")
        self.reject(self.multiplier, "n + 1", "n", "terminal_digest")

    def test_combination_coordinates(self):
        for before, after in [
                ("α • includeValues", "β • includeValues"),
                ("β • includeValues H j hj (restrict H c)", "β • includeValues H j hj (restrict H b)"),
                ("‖α * (p : ℚ_[p]) ^ a‖ ≤ 1", "‖α * (p : ℚ_[p]) ^ d‖ ≤ 1"),
                ("‖β * (p : ℚ_[p]) ^ d‖ ≤ 1", "‖α * (p : ℚ_[p]) ^ d‖ ≤ 1"),
                ("∧ ‖β *", "∨ ‖β *")]:
            with self.subTest(coordinate=before):
                self.reject(self.combination, before, after, "terminal_digest")

    def test_exact_lattice(self):
        types = audit.expected_types()
        prefix = audit.NAMESPACE + ".ExactLattice."
        self.assertNotIn("IsGalois", types[prefix + "criterion"])
        self.assertIn("IsGalois", types[prefix + "exact_of_independent"])
        for before, after in [
                ("[ContinuousAdd T]", "[T1Space T]"),
                ("j (r • x) = (r : ℚ_[p]) • j x", "j (r • x) = j x"),
                ("(hH : H = Stabilizer.pair", "(hH : H ≤ Stabilizer.pair"),
                ("∀ α β : ℚ_[p]", "∃ α β : ℚ_[p]"),
                ("Integral K.fixingSubgroup j hj b c α β ↔", "Integral K.fixingSubgroup j hj b c α β →"),
                ("Pointwise K.fixingSubgroup j hj b c α β", "Integral K.fixingSubgroup j hj b c α β")]:
            with self.subTest(condition=before):
                self.reject(self.exact_lattice, before, after, "terminal_digest")
        self.reject(self.witness, "Continuous (fun g : H => (u g : T)) ∧", "True ∧", "terminal_digest")
        self.reject(self.witness, "rational H j hj b c α β = includeValues",
                    "rational H j hj b c α α = includeValues", "terminal_digest")

    def test_degree_continuity(self):
        self.reject(self.degree, "(hb : Continuous b)", "(hb : True)", "terminal_digest")
        self.reject(self.degree, "(hc : Continuous c)", "(hc : True)", "terminal_digest")

    def test_continuous_division(self):
        for source in (self.continuous_division, self.realization):
            self.reject(source, "Continuous (fun h : H => (u h : T)) ∧", "True ∧",
                        "terminal_digest")
        self.reject(self.continuous_division, "[CompactSpace T]", "[T1Space T]", "terminal_digest")
        self.reject(self.sharp, "(hc : Continuous c)", "(hc : True)", "terminal_digest")
        self.reject(self.realization, "K.fixingSubgroup = Stabilizer.pair b c a d",
                    "K.fixingSubgroup ≤ Stabilizer.pair b c a d", "terminal_digest")

    def test_sharp_degree(self):
        for before, after in [
                ("Module.finrank ℚ K = index ^ 6", "Module.finrank ℚ K ≤ index ^ 6"),
                ("Divided K.fixingSubgroup j hj d c", "IntegralOver K.fixingSubgroup j hj d c"),
                ("Module.finrank ℚ K ∣ Module.finrank ℚ L",
                 "Module.finrank ℚ L ∣ Module.finrank ℚ K")]:
            with self.subTest(statement=before):
                self.reject(self.sharp, before, after, "terminal_digest")

    def test_stabilizer(self):
        for before, after in [
                ("b (x⁻¹ * y)", "b (x * y⁻¹)"),
                ("single b a ⊓ single c d", "single b a ⊓ single c a"),
                ("G ⧸ pair b c a d", "G ⧸ pair b c a a"),
                ("(pair b c a d).index = (p ^ (a + d)) ^ r",
                 "(pair b c a d).index = (p ^ (a + a)) ^ r")]:
            with self.subTest(coset=before):
                self.reject(self.stabilizer, before, after, "terminal_digest")

    def test_degree_bound(self):
        self.reject(audit.MANUSCRIPT, "s^6=|W|", "s^5=|W|", "passage_digest")
        self.reject(self.relative_index, "[C.Normal]", "[C.Normal] [H.Normal]", "terminal_digest")
        self.reject(self.relative_index, "Nat.card W ∣ H.index",
                    "H.index ∣ Nat.card W", "terminal_digest")
        self.reject(self.power_quotient, "(p ^ (a + b)) ^ d", "(p ^ (a + a)) ^ d",
                    "terminal_digest")
        self.reject(self.power_quotient, "(p ^ a) ^ d", "(p ^ a) ^ (d + 1)", "terminal_digest")
        self.reject(self.division, "/--", "/-", "non-doc comment")
        self.reject(self.degree, "/--", "/-", "non-doc comment")
        self.reject(self.control, "¬ (stabilizer", "(stabilizer", "terminal_digest")
        self.reject(self.division, "(C H : Subgroup G) [C.Normal]",
                    "(C H : Subgroup G) [C.Normal] [H.Normal]", "terminal_digest")
        for before, after in [
                ("index = p ^ (a + d)", "index = p ^ (a + a)"),
                ("j hj d c", "j hj d b"),
                ("index ^ 6 ∣", "index ^ 5 ∣"),
                ("index ^ 6 ≤", "index ^ 5 ≤")]:
            with self.subTest(assumption=before):
                self.reject(self.degree, before, after, "terminal_digest")

    def test_sources(self):
        self.reject(self.restriction, "/--", "/-", "non-doc comment")
        self.reject(self.restriction, "IsUnit (a - 1)", "IsUnit (a + 1)", "terminal_digest")
        self.reject(self.restriction, "theorem ", "private lemma ", "unsupported declaration")
        self.reject(self.translations, "(kernelHom q hk t).range", "⊥", "terminal_digest")
        self.reject(self.translations, "namespace ", "sorry\nnamespace ", "forbidden")
        self.reject(audit.AXIOM_AUDIT, "#check @", "#check @unused.", "type audit terminal")
        self.reject(audit.AXIOM_AUDIT, "#print axioms ", "#print axioms extra.", "axiom audit terminal")
        self.reject(audit.EXPECTED_AXIOMS, "propext", "unreviewed", "unapproved")
        types = audit.expected_types()
        types[next(iter(types))] += " → False"
        self.check({audit.EXPECTED_TYPES: json.dumps(types)}, error="terminal_digest")

    def test_print_options(self):
        option = "set_option pp.deepTerms true"
        text = audit.AXIOM_AUDIT.read_text().replace(option + "\n", "")
        before = text.replace("#check @", option + "\n#check @", 1)
        self.check({audit.AXIOM_AUDIT: before})
        for bad in (option + "\n" + option, "set_option pp.deepTerms false",
                    "set_option pp.maxSteps 100000"):
            self.check({audit.AXIOM_AUDIT: before.replace(option, bad)},
                       error="unexpected command")
        self.check({audit.AXIOM_AUDIT: text + "\n" + option + "\n"},
                   error="pp.deepTerms must precede")

    def test_incomplete_types(self):
        for terminal, truncated in [
                ("Degree.degree_of_independent", "∀ n : ℕ, ⋯ ∧ ⋯"),
                ("IndexExample.nonnormal_stabilizer", "have H := stabilizer G 0;")]:
            name = audit.NAMESPACE + "." + terminal
            with self.subTest(terminal=terminal):
                types = audit.expected_types()
                self.assertIn(name, types)
                types[name] = truncated
                self.check({audit.EXPECTED_TYPES: json.dumps(types)},
                           error=f"incomplete elaborated type for {name}")

    def test_log_parser(self):
        # Synthetic output exercises the parser only. It cannot certify a build.
        types, axioms = audit.expected_types(), audit.expected_axioms()
        log = ""
        for name, typ in types.items():
            log += f"info: AxiomAudit.lean:4:1: @{name} :\n  {typ}\n"
            payload = ("depends on axioms: [" + ", ".join(axioms[name]) + "]"
                       if axioms[name] else "does not depend on any axioms")
            log += f"'{name}' {payload}\n"
        self.check(log=log)
        self.check(log=log + "error: failed\n", error="error diagnostic")
        self.check(log=log.replace("propext", "foreign", 1), error="unapproved")
        self.check(log=log.replace(" :\n  ", " : False →\n  ", 1), error="elaborated type mismatch")
        for terminal, bad in [
                ("Degree.degree_of_independent", "⋯ ∧ ⋯"),
                ("IndexExample.nonnormal_stabilizer", "have H := stabilizer G 0;\nhave C := G;\nTrue")]:
            name = audit.NAMESPACE + "." + terminal
            self.check(log=log.replace(f"@{name} :\n  {types[name]}", f"@{name} :\n  {bad}"),
                       error=f"incomplete elaborated type for {name}")
        self.check(log=log + log, error="repeats")
        self.check(log="", error="axiom output mismatch")


if __name__ == "__main__":
    unittest.main()
