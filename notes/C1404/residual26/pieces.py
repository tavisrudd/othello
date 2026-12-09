import sys, json, time
sys.path.insert(0, '/home/tavis/src/othello/notes/C1404')
import c1404_exact26 as E
import sympy as sp
t=time.time()
S, perm = E.model_states()
oth=[s for s in S if s!=E.SIG]
Ts=[frozenset(x for x in range(25) if s[x]!=E.SIG[x]) for s in oth]
kd=[E.kerdim([(a-b)//2 for a,b in zip(E.SIG,s)]) for s in oth]
flats,hexes=E.enumerate_pieces(Ts,kd)
Bm=sp.Matrix(E.B12).T  # 25x12
def coeffs(L):
    return list(Bm.gauss_jordan_solve(sp.Matrix(L))[0])
out={'flats':[[ [int(c) if c.is_integer else str(c) for c in coeffs(E.ray(Ts[k]))] for k in f] for f in flats],
     'hexes':[[ [str(c) for c in coeffs(E.ray(Ts[k]))] for k in h] for h in hexes],
     'rays':{str(k):[str(c) for c in coeffs(E.ray(Ts[k]))] for k in range(129)},
     'kd':kd}
json.dump(out,open('pieces.json','w'))
print(len(flats),len(hexes),time.time()-t)
