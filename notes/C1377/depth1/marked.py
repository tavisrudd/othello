"""C1377: raw star logs of a marked Fano surface at an arbitrary residue t = s^2 modulo p.

Usage: sage -python marked.py SELMER_VERIFICATION_DIR P T S
Thin wrapper around k1_marked_sums.py of papers/sym5-fano-selmer/verification (read-only,
unmodified): only its function `parameter` is replaced, so that the pencil parameter is T
instead of the residue of -11 or -729/11.  Enumerator k1, chord recomputation on.  The
`source` field of the output is the placeholder "w".  Prints canonical JSON.
"""
import json
import sys

sys.dont_write_bytecode = True
selmer, p, t, s = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
sys.path.insert(0, selmer)
from sage.all import GF  # noqa: E402
import k1_marked_sums as m  # noqa: E402

m.parameter = lambda prime, source: GF(prime)(t)
print(json.dumps(m.marked_sums(p, "w", s, "k1", True, 4, False), indent=2, sort_keys=True))
