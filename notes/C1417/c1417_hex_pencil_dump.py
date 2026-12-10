"""C1417: dump the hexagon block pencil N(mu) = N0 + sum_b mu_b N_b (exact rationals) as JSON for
hc/hex_pencil.jl, plus the block data. Uses gen_hex_pencil.py's construction.
Replay: python3 -B c1417_hex_pencil_dump.py hex_witness.txt > hex_pencil.json"""
import json, runpy, sys
import sympy as sp
sys.argv = ["gen_hex_pencil.py", sys.argv[1], "0", "0", "0"]
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
    g = runpy.run_path("gen_hex_pencil.py")
N, mus = g["N"], g["mus"]
def mat(sub):
    return [[str(sp.nsimplify(N[i, j].subs(sub))) for j in range(13)] for i in range(15)]
zero = {m: 0 for m in mus}
N0 = mat(zero)
Nb = []
for m in mus:
    Nb.append([[str(sp.expand(N[i, j]).coeff(m)) for j in range(13)] for i in range(15)])
out = {"N0": N0, "Nb": Nb, "blocks": g["blocks"], "apex_block": g["apexb"], "free_blocks": g["free"],
       "signs": g["sgn"], "block_of": g["bof"]}
json.dump(out, sys.stdout)
