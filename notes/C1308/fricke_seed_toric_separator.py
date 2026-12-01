"""Find a Hecke separator on tame-level normalization modular symbols modulo seven."""

import argparse
import hashlib
import json
from functools import cache
from pathlib import Path

import numpy as np
from sage.all import GF, identity_matrix, matrix
from sage.modular.modsym.heilbronn import HeilbronnCremona

from fricke_seed_toric_dyadic import checkerboard_pairs, marked_type_action
from fricke_seed_toric_type import action, section

HERE = Path(__file__).resolve().parent
N = 47


def read(name):
    return json.loads((HERE / name).read_bytes())


def adj(m):
    a,b,c,d = m
    return (d,-b,-c,a)


class Symbols:
    def __init__(self, prime=7, root=None):
        self.prime, self.root = prime, root
        self.field = GF(prime)
        if root is not None:
            assert root**2 % prime == 3
        type2 = read('fricke_seed_toric_dyadic.json')
        self.blocks = type2['projector_signed_blocks']
        self.pairs = checkerboard_pairs()
        assert len(self.blocks) == 12
        self.kernel = {}
        for record in read('fricke_seed_toric_type.json')['orbit_rows']:
            for scale in range(1,N):
                pair = tuple(action((scale,0,0,1), x) for x in record['pair'])
                self.kernel[pair] = tuple(record['numerator'])
        assert len(self.kernel) == N*(N+1)
        self.dimension = (2 if root is None else 1)*12*(N-1)

    def tame_matrix(self, g):
        # Basis of 46 translates of the split-torus-fixed column. Evaluation on
        # (infinity,j) gives 46 on the diagonal and -1 off the diagonal.
        block = np.zeros((2,N-1,N-1), dtype=np.int32)
        infinity = action(g,N)
        for i in range(N-1):
            inverse = adj(section((infinity, action(g,i))))
            left = action(inverse,N)
            baseline = self.kernel[left, action(inverse,N-1)]
            for j in range(N-1):
                value = self.kernel[left, action(inverse,j)]
                block[:, j, i] = (value[0]-baseline[0],value[1]-baseline[1])
        return (block.astype(np.int64) * pow(N,-1,self.prime)) % self.prime

    @cache
    def operator(self, g):
        # Coset Gamma*h is labelled by h^{-1} acting on the standard pair.
        # The right Manin-symbol action consequently uses the inverse matrix.
        h = adj(g)
        signed = marked_type_action(h, self.pairs, self.blocks)
        restricted = np.zeros((12,12), dtype=np.int32)
        for i,(j,sign) in enumerate(signed):
            restricted[j,i] = sign
        a,b = self.tame_matrix(h)
        tame = np.block([[a, 3*b], [b, a]]) if self.root is None else a + self.root*b
        tame %= self.prime
        entries = np.kron(np.array(restricted, dtype=np.int32), tame)
        return matrix(self.field, entries % self.prime)

    def quotient(self):
        identity = identity_matrix(self.field,self.dimension)
        S = self.operator((0,-1,1,0))
        U = self.operator((0,-1,1,-1))
        assert S*S == identity and U**3 == identity
        relations = (identity+S).augment(identity+U+U*U)
        # Rows annihilating the relations identify coordinates on the quotient.
        annihilator = relations.left_kernel_matrix().echelon_form()
        pivots = annihilator.pivots()
        assert annihilator.matrix_from_columns(pivots) == identity_matrix(self.field,len(pivots))
        return annihilator, pivots

    def hecke(self, p, projection, pivots):
        hecke = sum((self.operator(tuple(map(int,h))) for h in HeilbronnCremona(p).to_list()), 0)
        action_on_quotient = (projection*hecke).matrix_from_columns(pivots)
        assert action_on_quotient*projection == projection*hecke
        return action_on_quotient


def compute():
    symbols = Symbols()
    projection, pivots = symbols.quotient()
    T3, T5 = (symbols.hecke(p, projection, pivots) for p in (3,5))
    assert T3*T5 == T5*T3
    dim = int(T3.nrows())
    identity = identity_matrix(symbols.field,dim)
    results = []
    for scale in range(7):
        op = T3 + scale*T5
        target = (-1 - 3*scale) % 7
        polynomial = op.minimal_polynomial()
        residue = int(polynomial(target))
        results.append({'scale': scale, 'target': target, 'target_kernel_dimension': dim-int((op-target*identity).rank()),
                        'minpoly_ascending': list(map(int,polynomial.list())), 'value_mod_7': residue})
        assert polynomial(op).is_zero()
        if residue:
            break
    joint = dim-int((T3+identity).stack(T5+3*identity).rank())
    return {'dimension_over_F7': dim, 'ambient_dimension_over_F7': symbols.dimension,
            'joint_kernel_dimension':joint, 'trials':results,
            'input_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in
                            ('fricke_seed_toric_dyadic.json','fricke_seed_toric_type.json')}}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    raw=(json.dumps(compute(),sort_keys=True,indent=2)+'\n').encode()
    path=Path(__file__).with_suffix('.json')
    if args.check:
        if raw != path.read_bytes():
            raise ValueError('Normalization separator certificate differs from replay')
        print('Normalization separator verified')
    else:
        path.write_bytes(raw)


if __name__ == '__main__':
    main()
