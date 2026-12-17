"""Regression cases from the guide previews and scanner edge cases."""
import unittest

from guide_candidates import candidates


class CandidateTests(unittest.TestCase):
    def test_clebsch(self):
        self.assertEqual(candidates(r"H=\begin{pmatrix}1 & 1 \\ 10 & 9\end{pmatrix}"), ["H"])
        self.assertEqual(candidates(r"\mathcal{U}(A), c_{ijk}=B_{ij}B_{jk}B_{ki}"),
                         [r"\mathcal{U}", "A", "c_{ijk}", "B_{ij}", "B_{jk}", "B_{ki}"])

    def test_noise(self):
        self.assertEqual(candidates(r"z(\tau)=\s_i\cos\tau+\mathrm i\s_j\sin\tau"),
                         ["z", r"\tau", r"\s_i", r"\s_j"])
        self.assertEqual(candidates(r"\varepsilon^{-3/2}\lambda^\pm P_- m_\star"),
                         [r"\varepsilon^{-3/2}", r"\lambda^\pm", "P_-", r"m_\star"])

    def test_cycle(self):
        self.assertEqual(candidates(r"E_{p/b}=C_p^{b-1}, C_\delta, C_{-1/a}"),
                         ["E_{p/b}", "C_p^{b-1}", r"C_\delta", "C_{-1/a}"])
        self.assertEqual(candidates(r"\mathrm{sign}(C_\delta)=\sigma"),
                         [r"C_\delta", r"\sigma"])

    def test_barrier(self):
        self.assertEqual(candidates(r"\sum d_i^3=6xyz,\qquad d_0=x+y+z"),
                         ["d_i^3", "x", "y", "z", "d_0"])
        self.assertEqual(candidates(r"F=u^2+v^2+w^2+2uvw"),
                         ["F", "u^2", "v^2", "w^2", "u", "v", "w"])

    def test_ignore_layout_and_prose(self):
        self.assertEqual(candidates(
            r"\begin{array}{cc}\operatorname*{arg\,min}_{i} a_i & "
            r"\underbrace{x}_{\text{a {nested} note}}\end{array}"), ["a_i", "x"])
        self.assertEqual(candidates("x% label y\n" + r"\text{ignored \{word\}} + z"), ["x", "z"])

    def test_nested_scripts_and_truncated_input(self):
        self.assertEqual(candidates(r"M_{i_{k},j}^{\alpha} X^\top_1"),
                         [r"M_{i_{k},j}^{\alpha}", r"X^\top_1"])
        self.assertEqual(candidates("x_{i"), ["x_{i"])
        self.assertEqual(candidates(""), [])


if __name__ == "__main__":
    unittest.main()
