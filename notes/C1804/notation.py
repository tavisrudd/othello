"""Resolve existing Reader file lists relative to the build adapters."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'papers/scripts'))
import reader_notation


def glossary(labels, files=None):
    if files is None:
        files = (Path(__file__).resolve().parents[2] /
                 'papers/conference-noise-metastability/notation/symbols.tex',)
    return reader_notation.glossary(labels, [Path(__file__).parent / name for name in files])
