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
        elif kind in Keyword.Type or value in TYPES:
            css = "type"
        elif kind in Keyword or value in {"∀", "∃", "↔", "→", "=>", ":=", "·"}:
            css = "keyword"
        elif kind is Name and value == name:
            css = "name"
        elif kind is Name and value in links:
            css = "reference"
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
