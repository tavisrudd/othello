"""Suggest TeX spellings in one guide math run for author review.

This lexical pass does not expand macros or decide mathematical meanings.
A script belongs to its base, even when the script contains an expression.
"""
import re


_WORD = re.compile(r"[A-Za-z]+")
_CONTROL = re.compile(r"\\(?:[A-Za-z]+|.)", re.S)
_IGNORED_ARG = set("""
    begin end text textrm textbf textit textsf texttt mbox operatorname
    label ref eqref tag hspace vspace color phantom hphantom vphantom
""".split())
_DECORATED = set("""
    mathbb mathcal mathfrak mathscr mathsf mathbf mathit boldsymbol
    hat widehat tilde widetilde bar overline vec dot ddot
""".split())
_SYNTAX = set("""
    left right middle big Big bigg Bigg bigl bigr Bigl Bigr biggl biggr
    Biggl Biggr displaystyle textstyle scriptstyle scriptscriptstyle
    begin end quad qquad enspace thinspace hfill limits nolimits
    frac tfrac dfrac binom sqrt underbrace overbrace overset underset
    sin cos tan cot sec csc arcsin arccos arctan sinh cosh tanh log ln exp
    det dim ker gcd sup inf max min lim limsup liminf arg mod bmod pmod
    sum prod int iint iiint oint bigcup bigcap partial nabla infty
    cdot times div pm mp ast star top perp circ vert Vert mid parallel
    ge geq le leq gt lt ne neq equiv approx sim simeq asymp propto gg ll
    gtrsim lesssim in notin subset subseteq supset supseteq cap cup setminus
    to mapsto gets longrightarrow rightharpoonup rightarrow leftarrow
    leftrightarrow Rightarrow Leftarrow Leftrightarrow implies iff
    lfloor rfloor lceil rceil langle rangle lvert rvert lVert rVert
    dots ldots cdots vdots ddots forall exists neg land lor
""".split())
_SPACE = re.compile(r"\s*")


def _atom_end(tex, i):
    """Consume a TeX argument, including balanced groups and escaped braces."""
    i = _SPACE.match(tex, i).end()
    if i == len(tex):
        return i
    if tex[i] != "{":
        control = _CONTROL.match(tex, i)
        if not control:
            return i + 1
        end = control.end()
        if control[0][1:] in _DECORATED | _IGNORED_ARG | {"mathrm"}:
            return _atom_end(tex, end)
        return end
    depth = 1
    i += 1
    while i < len(tex) and depth:
        if tex[i] == "\\":
            i += 2
            continue
        depth += (tex[i] == "{") - (tex[i] == "}")
        i += 1
    return min(i, len(tex))


def candidates(tex: str) -> list[str]:
    """Return distinct exact spellings in order, including any attached scripts."""
    seen = {}
    i = 0
    while i < len(tex):
        start = i
        control = _CONTROL.match(tex, i)
        word = _WORD.match(tex, i)
        if control:
            name = control[0][1:]
            i = control.end()
            if name in _IGNORED_ARG or name == "mathrm":
                if name == "operatorname" and tex.startswith("*", i):
                    i += 1
                arg = _SPACE.match(tex, i).end()
                i = _atom_end(tex, i)
                if name == "begin" and tex[arg:i] == "{array}":
                    i = _atom_end(tex, i)
                continue
            if name in _DECORATED:
                i = _atom_end(tex, i)
            elif name in _SYNTAX or not name.isalpha():
                continue
        elif word:
            i = word.end()
            # Juxtaposition is common in short products such as xyz or Cz.
            # Leave longer words and bare operator names out of suggestions.
            if len(word[0]) > 3 or word[0] in _SYNTAX:
                continue
            for factor in word[0][:-1]:
                seen[factor] = None
            start = i - 1
        elif tex[i] in "_^":
            i = _atom_end(tex, i+1)
            continue
        elif tex[i] == "%":
            i = tex.find("\n", i)
            if i < 0:
                break
            continue
        else:
            i += 1
            continue
        while True:
            script = _SPACE.match(tex, i).end()
            if script == len(tex) or tex[script] not in "_^":
                break
            i = _atom_end(tex, script+1)
        seen[tex[start:i]] = None
    return list(seen)
