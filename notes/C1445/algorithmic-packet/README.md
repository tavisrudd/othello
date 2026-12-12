# Research packet II

Scope: all new research discussed after `skewness_agent_handoff_ed9d71a.md`, plus the intervening significance and publication assessment. The earlier handoff already contains the information-geometry, K3, Bayesian and quantum-rotor developments; this supplement does not duplicate those proofs.

- `research_report.md`: canonical editable report for the research agent (Markdown + TeX math).
- `research_report.pdf`: typeset report, for reading and sharing.
- `research_report.tex`: editable standalone LaTeX generated from the Markdown (minor layout adjustment to contents).
- `verify.py`: standard-library Python finite exact verification script.
- `verification.txt`: output from an actual run of the script.

Run `python3 verify.py` to reproduce the checks. Compile the LaTeX with `pdflatex research_report.tex` twice (or until the contents stabilize). The PDF and report are a research handoff, not independently certified publications. The key unresolved dependencies and corrected arguments are identified in the summary and final sections. No fast arithmetic implementation is benchmarked by the finite verification script.
