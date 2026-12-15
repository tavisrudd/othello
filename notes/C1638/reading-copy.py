"""Assemble the private C1638 proof records. Run with Python 3 and Pandoc.
Pass a temporary output directory and optionally --extras for the supplement.
Run latexmk -xelatex there.
The Org records are authoritative. This does no mathematical computation.
"""
from pathlib import Path
import re
import subprocess
import sys

src = Path(__file__).resolve().parent
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
parts = [
    ("probes", "What numerical tests identify"),
    ("geometry", "What helper observations identify"),
    ("distance", "Errors in the conic pair data"),
    ("robust", "Buying helpers before failures"),
]
tex = r"""\documentclass[11pt,a4paper]{article}
\usepackage[margin=26mm,headheight=15pt]{geometry}
\usepackage{amsmath,amssymb,fontspec,xcolor,enumitem,booktabs,longtable}
\usepackage{fancyhdr,needspace}
\usepackage{hyperref}
\definecolor{ink}{HTML}{123C51}
\definecolor{accent}{HTML}{116762}
\hypersetup{colorlinks=true,linkcolor=accent,urlcolor=accent,
pdftitle={C1638 | Extensions of compositional-recovery | Private proof records}}
\setmainfont{Latin Modern Roman}
\setmonofont{Latin Modern Mono}[Scale=0.90]
\newcommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\raggedright
\setlength{\parskip}{5pt}\setlength{\parindent}{0pt}
\emergencystretch=4em
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\color{ink}C1638\quad / \quad compositional-recovery}
\fancyhead[R]{\small\color{ink}Private proof records}
\fancyfoot[L]{\footnotesize\color{ink}15 December 2026}
\fancyfoot[R]{\small\color{ink}\thepage}
\setcounter{tocdepth}{2}
\setcounter{secnumdepth}{2}
\renewcommand{\contentsname}{Reading order}
\begin{document}
{\Large\bfseries\color{ink}Extensions of compositional-recovery}\par
{\large Research notebook \hfill C1638}\par
\textbf{Private.} Collected proof records for discussion. The source
files under \texttt{notes/C1638} carry the evidence and decisions.
The companion manuscript and its publication remain undecided.
The revised article includes the sharp dual dimension theorem in Proposition A.5.

\textbf{Start with P3.} When the target is a plane in a cubic extension,
the position of the local helper directions determines which experiments
are decisive. P1 and P2 give the general comparison and reconstruction
procedures. P4 extends the experiment to arbitrary target dimension.

\textbf{For noisy observations,} read G1--G3, then Part 3. The elementary
bound in G4 is strengthened there to correction of fifteen wrong pair bits.
The arithmetic interpretation in G6 concerns marked witnesses only.
Part 4 independently treats purchases made before failures.
Each part specifies its own notation.

\bigskip\hrule\medskip
{\large\bfseries\color{ink}What to measure}\par
\textbf{An operational price.} Request a $t$-dimensional target and ask
how many helpers first suffice when the chosen local helpers alone
fail. With no local point in the target and $\gcd(t,k)=1$, the answers
at price $t+1$ on $t+2$ blocks recover the column directions together
with the target, up to a common field multiplier. The experiment uses a
single linear relation among the external coordinates.

\textbf{A pivotal probability.} For a hidden block of the binary
code in G1, switch one helper on and measure the change in another
coordinate's recovery probability. Under confinement, one measurement
at survival probability $1/4$ per pair, at the precision in G2,
recovers the minimum repair counts. Their parity retains the plane,
its conic and the hidden partition.

\textbf{A purchase before loss.} For unit prices, increasing the loss
budget by one raises the first cost of a purchase requiring external
help by at least one. At the MDS boundary a one-helper saving in the
repair radius can force a Steiner system.

\vfill
{\small\color{ink}Evidence limits\quad / \quad Human arguments.
Finite inputs retain the verification assumptions of the cited papers.
No priority assessment or new formal verification.}
\clearpage\tableofcontents
"""
extras = sys.argv[2:] == ["--extras"]
if extras:
    parts = [
        ("extra-dichotomy", "The exact ambiguity of repair prices"),
        ("extra-lifts", "What minimal repairs retain"),
        ("extra-tag-table", "From a tag table to exact decision counts"),
        ("reductions", "Underlying constructions"),
    ]
    tex = tex.split(r"\begin{document}")[0].replace(
        "Extensions of compositional-recovery", "Repair prices and lifted repairs"
    ) + r"""\begin{document}
{\Large\bfseries\color{ink}Repair prices and lifted repairs}\par
{\large Supplement to the research notebook \hfill C1638}\par
The storage operator knows the public codes, block boundaries, helper
prices and target. There is no adversary. The question is which features
of the construction the operator can read from a given summary alone.
All costs of reading a table count entries, without charging for the
calculation of an entry.

\bigskip\hrule\medskip
\textbf{How much ambiguity can a price leave?} Part 1 gives a criterion
in terms of a subfield. Read its last two sections for the sharp count.
Already in dimension three over the binary field, nine different
answers can fit one table in degree six. Eight still agree when the
full lift table is added. P1--P5 refer to Part 1 of
\texttt{records.pdf}. The weighted experiment R2 is in Part 4 here.

\textbf{What does one extra coordinate record?} Part 2 starts with
the sets of occupied fibres. Part 3 keeps successively more detail.
Its final theorem counts the decisions needed for a fixed helper list.
Each additional independent target coordinate saves exactly a power
of the field size. R3 in Part 4 gives the counting formulas.

\textbf{Attribution.} The guaranteed-line case is due to Huang,
building on H\'eger, Patk\'os and Tak\'ats. The chart calculation
uses the classical affine covering bound. See the decision and
subspace audits for the overlap with Yun and the other sources.
Letter keys in Part 4 refer to \texttt{audit-inverse.org}.

\vfill
{\small\color{ink}Private proof records\quad / \quad 15 December 2026.
The Org sources in \texttt{notes/C1638} govern. No priority verdict,
formal verification or publication decision.}
\clearpage\tableofcontents
"""
for stem, title in parts:
    s = (src / (stem + ".org")).read_text()
    if stem == "reductions":
        s = s[s.index("* R2."):s.index("* R4.")]
    if extras:
        s = re.sub(r"\{(k|d|\\ell)\\brack\s*(\w)\}", r"\\genfrac{[}{]}{0pt}{}{\1}{\2}", s)
    s = re.sub(r"(?ms)^:PROPERTIES:\n.*?^:END:\n", "", s)
    s = re.sub(r"(?m)^#\+.*\n", "", s)
    s = re.sub(r"\[\[file:[^]]+\]\[([^]]+)\]\]", r"\1", s)
    s = re.sub(r"(?m)^(\*+) ", r"*\1 ", s)
    if stem == "geometry":
        for a, b in [("I=D^⊥",r"\(I=D^\perp\)"),("L=F_(2^42)",r"\(L=\mathbb F_{2^{42}}\)"),
                     ("d=d(O^⊥)",r"\(d=d(O^\perp)\)"),("q_(a_i)",r"\(q_{a_i}\)"),
                     ("xyᵀ+yxᵀ",r"\(xy^T+yx^T\)"),("F_11",r"\(\mathbb F_{11}\)")]:
            s = s.replace(a,b)
        # Use math glyphs for the four text-only displays in this record.
        for a, b in [
            ("0 ≤ M_ij − P_ij(p)/p^10 ≤ binom(b_i,2) p^6.",r"0\le M_{ij}-P_{ij}(p)/p^{10}\le\binom{b_i}{2}p^6."),
            ("rank Δ ≤ 2h.",r"\operatorname{rank}\Delta\le2h."),
            ("w=x³−27,    J(x)=(w+27)(w+3)³/w,    q_a(x)=x²+ax+a².",r"w=x^3-27,\quad J(x)=(w+27)(w+3)^3/w,\quad q_a(x)=x^2+ax+a^2."),
            ("min { d(ker G)−1, λ_G(t) }.",r"\min\{d(\ker G)-1,\lambda_G(t)\}."),
        ]:
            assert s.count("  " + a) == 1
            s = s.replace("  " + a, "\\[\n"+b+"\n\\]")
        for a,b in zip("ΔΦδλᵀ−≠≤≥⊥²³", [r"\Delta",r"\Phi",r"\delta",r"\lambda",r"{}^T","-",r"\ne",r"\le",r"\ge",r"\perp",r"{}^2",r"{}^3"]):
            s = s.replace(a, "\\(" + b + "\\)")
    body = subprocess.run(["pandoc","-f","org-smart","-t","latex","--wrap=none"],
                          input=s,text=True,check=True,capture_output=True).stdout
    body = re.sub(r"\\label\{([^}]+)\}", lambda m: r"\label{"+stem+"-"+m[1]+"}", body)
    tex += r"\clearpage\section{" + title + "}\n"
    tex += r"{\small\color{accent}\texttt{" + stem + ".org}}\\par\n"
    tex += body + "\n"
(out / ("extras.tex" if extras else "records.tex")).write_text(tex + "\\end{document}\n")
