"""Classify Lean source at build time. Unstyled runs stay plain strings."""
from pygments.lexers import get_lexer_by_name
from pygments.token import Comment, Keyword, Name, Number, String

LEAN = get_lexer_by_name("lean4")
# The Lean lexer treats tactic notation as ordinary names.
TACTICS = set("""
apply by_cases case change constructor decide exact exact_mod_cast ext
field_simp fin_cases funext intro intros linarith linear_combination
nlinarith norm_num omega push_cast push_neg rcases refine rfl ring ring_nf
rintro rw set simp simpa simp_all split subst suffices trivial unfold
""".split())
TYPES = set("Fin Finset Int Nat Real Complex Matrix Set Pi CommRing ℝ ℂ ℤ ℕ ℚ".split())


def tokens(text, name, links):
    runs = []
    for _, kind, value in LEAN.get_tokens_unprocessed(text):
        if kind in Comment:
            css = "comment"
        elif kind in Number or kind in String:
            css = "literal"
        elif kind in Keyword.Type or value in TYPES or (not name and value == 'C'):
            css = "type"
        elif kind in Keyword or value in {"∀", "∃", "↔", "→", "=>", ":=", "·"}:
            css = "keyword"
        elif kind is Name and value == name:
            css = "name"
        elif kind is Name and value in links:
            css = "reference"
        elif kind is Name and name == '' and any(c.isupper() for c in value[1:]):
            css = "name"
        elif kind is Name and value in TACTICS:
            css = "tactic"
        else:
            if runs and isinstance(runs[-1], str):
                runs[-1] += value
            else:
                runs.append(value)
            continue
        runs.append([css, value])
    if "".join(t if isinstance(t, str) else t[1] for t in runs) != text:
        raise ValueError(f"Lexer changed source text for {name}")
    return runs


# Presentation only. Match the pilot's literal notation, leaving all other
# prose untouched. In particular R denotes a matrix in the second claim.
MATH = {
    'a != b': r'a \ne b', 'a < b': 'a < b', 'tau': r'\tau', 'eps': r'\varepsilon',
    'R/piZ': r'\mathbb{R}/\pi\mathbb{Z}', '(0, pi/2)': r'(0,\pi/2)',
    'K_6': 'K_6', 's_a': 's_a', 's_b': 's_b', 'C z = 3 z': 'Cz=3z',
    'E(z) >= -15': r'E(z)\ge -15', 'E(z) = -15': 'E(z)=-15',
    '{E = -15}': r'\{E=-15\}', 'gamma_ab(tau)': r'\gamma_{ab}(\tau)',
    'gamma_ab': r'\gamma_{ab}', 'sin 2 tau = 0': r'\sin 2\tau=0',
    '|z_k| = 1': '|z_k|=1', '|c| = 1': '|c|=1',
    's_a(k) exp(i s_a(k) s_b(k) tau)': r's_a(k)\exp(i s_a(k)s_b(k)\tau)',
    's_a cos tau + i s_b sin tau': r's_a\cos\tau + i s_b\sin\tau',
    '-(1/2) Re(z^* C z)': r'-\tfrac12\operatorname{Re}(z^*Cz)',
    'S = {k : s_a k = s_b k}': r'S=\{k:s_a k=s_b k\}',
    'R^T': 'R^T', 'W_1': 'W_1', 'W_0 = A + B': 'W_0=A+B',
    'G = W_1^2 = diag(R R^T, R^T R)': r'G=W_1^2=\operatorname{diag}(RR^T,R^TR)',
    'W(c) = W_0 + c W_1': 'W(c)=W_0+cW_1', '|S| = 4': '|S|=4',
    'W_0 W_1 + W_1 W_0 = 0': 'W_0 W_1+W_1 W_0=0',
    'W_0^2 + W_1^2 = 9 I': 'W_0^2+W_1^2=9I', 'W_1 = W_1^T': 'W_1=W_1^T',
    'W_1^3 = 8 W_1': 'W_1^3=8W_1', 'G^2 = 8 G': 'G^2=8G',
    'tr G = 48': r'\operatorname{tr}G=48', 'tr_S G = 24': r'\operatorname{tr}_S G=24',
    'W(c)^2 = 9 I - (1 - c^2) G': 'W(c)^2=9I-(1-c^2)G',
    'W(cos 2 tau)^2 = 9 I - sin^2(2 tau) G': r'W(\cos 2\tau)^2=9I-\sin^2(2\tau)G',
    '3 I - W(cos 2 tau)': r'3I-W(\cos 2\tau)', 'h_j = 8/9': 'h_j=8/9',
    '3(1 +/- sqrt(1 - (8/9) sin^2(2 tau)))': r'3(1\pm\sqrt{1-\tfrac89\sin^2(2\tau)})',
}
INLINE = {
    'agrees', 'decide', 'Fin 2', 'Fin 6', 'z : Fin 10 -> C', 'a, b : Fin 6',
    'phaseEnergy z', 'binaryEigenstate a', 'arcPoint a b eps t',
    'quadratureCircle a b tau',
}


def inline(text, names):
    """Split a claim into text, Lean names and typeset expressions."""
    import re
    definitions = set(re.findall(r'\b[a-z]+[A-Z]\w*\b', text))
    keys = sorted(MATH.keys() | INLINE | names | definitions, key=len, reverse=True)
    parts = re.split(r'(?<!\w)(' + '|'.join(map(re.escape, keys)) + r')(?!\w)', text)
    for i, value in enumerate(parts):
        if i % 2 == 0:
            yield value
        elif value in MATH:
            yield ['math', MATH[value]]
        else:
            yield ['code', tokens(value, '', names)]
