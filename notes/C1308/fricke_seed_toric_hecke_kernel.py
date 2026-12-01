"""Reduce the marked Brandt operators and bound the target Hecke multiplicity.

A split-prime rank gives a characteristic-zero upper bound. At seven, compute
over F_49 by restriction of scalars and test the individual Hecke equations.
"""

import argparse
import base64
from functools import cache
import hashlib
from itertools import combinations
import json
from math import isqrt
from pathlib import Path
import subprocess
import tempfile

import numpy as np

from fricke_seed_toric_dyadic import checkerboard_pairs


HERE = Path(__file__).resolve().parent
P = 47
TARGET = {"3": -1, "5": -3}
DYADIC_GENERATORS = ((1, 1, 0, 1), (0, 1, 1, 0), (3, 0, 0, 1), (5, 0, 0, 1))


def projective_lines(modulus):
    """Use coordinates (x,1), then (1,y) with y even at dyadic modulus."""
    secondary = (0,) if modulus == P else range(0, modulus, 2)
    return [(x, 1) for x in range(modulus)] + [(1, y) for y in secondary]


def action(matrix, modulus):
    a, b, c, d = matrix
    result = []
    for x, y in projective_lines(modulus):
        u, v = (a*x + b*y) % modulus, (c*x + d*y) % modulus
        vertical_is_unit = v != 0 if modulus == P else v % 2 != 0
        if vertical_is_unit:
            result.append(u * pow(v, -1, modulus) % modulus)
        else:
            coordinate = v * pow(u, -1, modulus) % modulus
            result.append(modulus + (coordinate//2 if modulus != P else 0))
    assert len(set(result)) == len(result)
    return result


def reduction_16_to_8(line):
    if line < 16:
        return line % 8, 1 if line < 8 else -1
    return 8 + (line-16) % 4, 1 if line < 20 else -1


LIFT = tuple(range(8)) + tuple(range(16, 20))
DYADIC_PAIRS = tuple((i, j) for i, j in combinations(range(12), 2)
                     if (i % 2 if i < 8 else 2) != (j % 2 if j < 8 else 2))
DYADIC_INDEX = {pair: i for i, pair in enumerate(DYADIC_PAIRS)}


@cache
def dyadic_signed_action(matrix):
    full = action(matrix, 16)
    result = []
    for row, col in DYADIC_PAIRS:
        target_row, sign_row = reduction_16_to_8(full[LIFT[row]])
        target_col, sign_col = reduction_16_to_8(full[LIFT[col]])
        sign = sign_row*sign_col
        assert reduction_16_to_8(full[LIFT[row] + (8 if row < 8 else 4)]) == (
            target_row, -sign_row)
        assert reduction_16_to_8(full[LIFT[col] + (8 if col < 8 else 4)]) == (
            target_col, -sign_col)
        if target_row > target_col:
            target_row, target_col = target_col, target_row
            sign = -sign
        result.append((DYADIC_INDEX[target_row, target_col], sign))
    assert len(set(row for row, _ in result)) == len(DYADIC_PAIRS)
    return tuple(result)


def dyadic_action(matrix):
    result = np.zeros((48, 48), dtype=np.int64)
    for col, (row, sign) in enumerate(dyadic_signed_action(matrix)):
        result[row, col] = sign
    return result


def dyadic_commutant():
    """Enumerate signed orbits on matrix coordinates under conjugation."""
    generators = [dyadic_signed_action(matrix) for matrix in DYADIC_GENERATORS]
    visited = set()
    basis = []
    for initial in ((i, j) for i in range(48) for j in range(48)):
        if initial in visited:
            continue
        orbit = {initial: 1}
        stack = [initial]
        valid = True
        while stack:
            i, j = pair = stack.pop()
            for generator in generators:
                (x, xsign), (y, ysign) = generator[i], generator[j]
                sign = orbit[pair]*xsign*ysign
                if (x, y) in orbit:
                    valid &= sign == orbit[x, y]
                else:
                    orbit[x, y] = sign
                    stack.append((x, y))
        visited.update(orbit)
        if valid:
            entry = np.zeros((48, 48), dtype=np.int64)
            for (row, col), sign in orbit.items():
                entry[row, col] = sign
            basis.append(entry)
    return basis


def section(pair):
    lines = projective_lines(P)
    (a, c), (b, d) = (lines[line] for line in pair)
    return a, b, c, d


def tame_type(path, prime, root):
    """Return the type projector on the independent pairs x<y."""
    data = json.loads(path.read_bytes())
    assert data["denominator"] == 2256 and data["exponent_for_displayed_column"] == 1
    assert data["positive_negative_embedding_exponents"] == [5, 1]
    # The factor of two restricts to the independent antisymmetric pair basis.
    scale = 2 * pow(data["denominator"], -1, prime)
    column = {}
    for row in data["orbit_rows"]:
        a, b = row["numerator"]
        for unit in range(1, P):
            x, y = ((line*unit % P if line != P else P) for line in row["pair"])
            column[x, y] = (scale*a % prime, -scale*b % prime)
    assert len(column) == 2256
    assert all(all(a == -b % prime for a, b in zip(value, column[y, x]))
               for (x, y), value in column.items())
    pairs = tuple(combinations(range(P+1), 2))
    coefficients = np.empty((len(pairs), len(pairs), 2), dtype=np.int64)
    for j, pair in enumerate(pairs):
        a, b, c, d = section(pair)
        inverse = action((d, -b, -c, a), P)
        coefficients[:, j] = [column[inverse[x], inverse[y]] for x, y in pairs]
    rational, irrational = coefficients.transpose(2, 0, 1)
    # Type 5 is the chosen positive coefficient embedding.
    if root is not None:
        return (rational + root*irrational) % prime
    # On the basis 1, sqrt(3), use the regular representation of F_49 over F_7.
    field_generator = np.array([[0, 3], [1, 0]], dtype=np.int64)
    return (np.kron(rational, np.eye(2, dtype=np.int64))
            + np.kron(irrational, field_generator)) % prime


def rref(matrix, prime):
    """Eliminate over a small prime field and return matrix and pivot columns."""
    matrix = np.array(matrix, dtype=np.int64) % prime
    pivots = []
    for col in range(matrix.shape[1]):
        cursor = len(pivots)
        nonzero = np.flatnonzero(matrix[cursor:, col])
        if not nonzero.size:
            continue
        row = cursor + nonzero[0]
        matrix[[row, cursor]] = matrix[[cursor, row]]
        matrix[cursor] = matrix[cursor]*pow(int(matrix[cursor, col]), -1, prime) % prime
        coefficients = matrix[:, col].copy()
        coefficients[cursor] = 0
        matrix -= coefficients[:, None]*matrix[cursor]
        matrix %= prime
        pivots.append(col)
        if len(pivots) == matrix.shape[0]:
            break
    return matrix, pivots


class Subspace:
    """An image basis and coordinate map chosen from independent rows."""

    def __init__(self, matrix, prime):
        _, columns = rref(matrix, prime)
        self.basis = matrix[:, columns] % prime
        _, self.rows = rref(self.basis.T, prime)
        self.dimension = len(columns)
        self.prime = prime
        augmented = np.hstack([self.basis[self.rows], np.eye(self.dimension, dtype=np.int64)])
        rr, pivots = rref(augmented, prime)
        assert pivots == list(range(self.dimension))
        self.inverse = rr[:, self.dimension:]
        assert np.array_equal(self.coordinates(self.basis), np.eye(self.dimension, dtype=np.int64))

    def coordinates(self, matrix):
        return self.inverse @ matrix[self.rows] % self.prime

    def restrict(self, operator):
        result = self.coordinates(operator @ self.basis)
        assert np.array_equal(operator @ self.basis % self.prime,
                              self.basis @ result % self.prime)
        return result


class TameAction:
    def __init__(self, path, prime, root):
        projector = tame_type(path, prime, root)
        self.space = Subspace(projector, prime)
        self.residue_degree = 2 if root is None else 1
        assert self.space.dimension == 46*self.residue_degree
        assert np.array_equal(gemm(projector, self.space.basis, prime), self.space.basis)
        self.pairs = tuple(combinations(range(P+1), 2))
        self.index = {pair: i for i, pair in enumerate(self.pairs)}
        self.prime = prime

    @cache
    def matrix(self, matrix):
        permutation = action(matrix, P)
        basis = self.space.basis.reshape(len(self.pairs), self.residue_degree, -1)
        image = np.empty_like(basis)
        for source, (x, y) in enumerate(self.pairs):
            a, b = permutation[x], permutation[y]
            if a < b:
                image[self.index[a, b]] = basis[source]
            else:
                image[self.index[b, a]] = -basis[source]
        image = image.reshape(self.space.basis.shape)
        result = self.space.coordinates(image)
        assert np.array_equal(self.space.basis @ result % self.prime, image % self.prime)
        return result


def dyadic_spaces(prime):
    identity, first, second, involution = dyadic_commutant()
    assert np.array_equal(identity, np.eye(48, dtype=np.int64))
    assert np.array_equal(first @ first, 2*(identity + involution))
    assert np.array_equal(second @ second, 2*(identity - involution))
    assert np.array_equal(first @ second, np.zeros_like(identity))
    assert np.array_equal(involution @ involution, identity)
    assert np.array_equal(first @ involution, first)
    assert np.array_equal(second @ involution, -second)
    spaces = {}
    for label, support, operator in ((1, identity + involution, first),
                                      (-1, identity - involution, second)):
        for sign in (1, -1):
            # The two sign projectors on this support are (1±C±A)/4.
            projector = (support + sign*operator)*pow(4, -1, prime) % prime
            assert np.array_equal(projector @ projector % prime, projector)
            space = Subspace(projector, prime)
            assert space.dimension == 12
            spaces[label, sign] = space
    total = np.hstack([space.basis for space in spaces.values()])
    assert len(rref(total, prime)[1]) == 48
    return spaces


def type_projector(path, prime):
    """Transport the character-formula projector to this file's basis."""
    data = json.loads(path.read_bytes())
    denominator = data["projector_block_denominator"]
    assert denominator == 4 and data["marked_type_dimension"] == 12

    def coordinates(vector):
        x, y = vector
        if y % 2:
            line = x*pow(y, -1, 16) % 16
        else:
            line = 16 + (y*pow(x, -1, 16) % 16)//2
        return reduction_16_to_8(line)

    positions = []
    for first, second in checkerboard_pairs():
        i, first_sign = coordinates(first)
        j, second_sign = coordinates(second)
        positions.append((DYADIC_INDEX[min(i, j), max(i, j)],
                          first_sign*second_sign*(1 if i < j else -1)))
    assert len({i for i, _ in positions}) == 48
    basis = np.zeros((48, 12), dtype=np.int64)
    for column, support in enumerate(data["projector_signed_blocks"]):
        for original, sign in support:
            row, orientation = positions[original]
            basis[row, column] = sign*orientation
    assert np.array_equal(basis.T @ basis, 4*np.eye(12, dtype=np.int64))
    return basis @ basis.T * pow(denominator, -1, prime) % prime


def gemm(left, right, prime):
    # With the small primes used here a balanced dot product fits exactly in a double.
    assert left.shape[1]*(prime//2)**2 < 2**53
    left = (np.asarray(left, dtype=np.float64) + prime//2) % prime - prime//2
    right = (np.asarray(right, dtype=np.float64) + prime//2) % prime - prime//2
    return (left @ right) % prime


class BrandtBlock:
    def __init__(self, operators, dyadic, tame, prime):
        self.operators = operators
        self.dyadic = dyadic
        self.tame = tame
        self.prime = prime
        self.full_dimension = dyadic.dimension*tame.space.dimension

        self.expansion = {}
        self.restriction = {}
        self.indices = {}
        frobenius = operators["F"]
        offset = 0
        fixed = 0
        for node, links in enumerate(frobenius):
            (link,) = links
            target = link["target"]
            if target < node:
                continue
            transport = self.transport(link)
            identity = np.eye(self.full_dimension, dtype=np.int64)
            if target == node:
                assert np.array_equal(gemm(transport, transport, prime), identity)
                space = Subspace(identity - transport, prime)
                fixed += 1
                assert space.dimension*2 == self.full_dimension
                assert np.array_equal(gemm(transport, space.basis, prime),
                                      -space.basis % prime)
                self.expansion[node] = (node, space.basis)
                self.restriction[node] = space
                dimension = space.dimension
            else:
                (reverse,) = frobenius[target]
                assert reverse["target"] == node
                assert np.array_equal(gemm(self.transport(reverse), transport, prime), identity)
                self.expansion[node] = (node, None)
                self.expansion[target] = (node, -transport)
                self.restriction[node] = None
                dimension = self.full_dimension
            self.indices[node] = slice(offset, offset + dimension)
            offset += dimension

        self.dimension = offset
        assert fixed == 7 and len(self.expansion) == 29
        assert self.dimension == 8004*tame.residue_degree

    def transport(self, link):
        local2 = self.dyadic.restrict(dyadic_action(tuple(link["16"])))
        local47 = self.tame.matrix(tuple(link["47"]))
        return np.kron(local2, local47) % self.prime

    def shifted_sum(self, weights):
        prime = self.prime
        result = np.zeros((self.dimension, self.dimension), dtype=np.uint8)
        shift = sum(weights[key]*TARGET[key] for key in weights)
        diagonal = np.diag_indices(self.dimension)
        result[diagonal] = -shift % prime

        for key, weight in weights.items():
            for node, links in enumerate(self.operators[key]):
                source, extension = self.expansion[node]
                for link in links:
                    target = link["target"]
                    if target not in self.restriction:
                        continue
                    local = self.transport(link)
                    if extension is not None:
                        local = gemm(local, extension, prime)
                    projection = self.restriction[target]
                    if projection is not None:
                        local = gemm(projection.inverse, local[projection.rows], prime)
                    summed = result[self.indices[target], self.indices[source]]
                    summed[:] = (summed + (weight % prime)*local) % prime
        return result

    def apply_shift(self, key, vectors):
        """Apply the shifted operator through the geometric links."""
        prime = self.prime
        vectors = np.asarray(vectors, dtype=np.int64)
        values = {}
        for node, (source, extension) in self.expansion.items():
            value = vectors[self.indices[source]]
            values[node] = (value if extension is None else
                            gemm(extension, value, prime).astype(np.int64))
        output = {node: np.zeros_like(values[node]) for node in values}
        for node, links in enumerate(self.operators[key]):
            for link in links:
                output[link["target"]] += gemm(self.transport(link), values[node], prime).astype(
                    np.int64)
        for node, (source, extension) in self.expansion.items():
            if extension is not None:
                if node == source:
                    comparison = gemm(extension, self.restriction[source].coordinates(output[source]),
                                      prime)
                else:
                    comparison = gemm(extension, output[source], prime)
                assert np.array_equal(comparison, output[node] % prime)
        if key == "19":
            # a_19(g) = -sqrt(3) in this coefficient embedding.
            result = self.multiply_by_generator(vectors)
        else:
            result = -TARGET[key]*vectors
        for node, projection in self.restriction.items():
            local = output[node]
            result[self.indices[node]] += local if projection is None else projection.coordinates(
                local)
        return result % prime

    def marked_coefficients(self, vector):
        """Yield coefficients for each midpoint, checkerboard and antisymmetric tame pair."""
        assert self.tame.residue_degree == 2 and vector.shape == (self.dimension,)
        for node in range(len(self.expansion)):
            source, extension = self.expansion[node]
            local = vector[self.indices[source]]
            expanded = local if extension is None else extension @ local % self.prime
            expanded = expanded.reshape(self.dyadic.dimension, self.tame.space.dimension)
            coefficients = (self.dyadic.basis @ expanded @ self.tame.space.basis.T
                            % self.prime).reshape(48, -1, 2)
            yield node, coefficients

    def first_coefficient(self, vector):
        for node, coefficients in self.marked_coefficients(vector):
            nonzero = np.argwhere(np.any(coefficients, axis=2))
            if nonzero.size:
                i, j = nonzero[0]
                return (node, int(i), int(j)), coefficients[i, j]
        raise ValueError("zero eigenvector")

    def multiply_by_generator(self, vector):
        assert self.tame.residue_degree == 2
        basis = self.tame.space.basis.reshape(-1, 2, self.tame.space.dimension)
        product = np.stack([3*basis[:, 1], basis[:, 0]], axis=1).reshape(
            self.tame.space.basis.shape)
        generator = self.tame.space.coordinates(product)
        assert np.array_equal(self.tame.space.basis @ generator % self.prime,
                              product % self.prime)
        coefficient_product = np.kron(np.eye(self.dyadic.dimension, dtype=np.int64), generator)
        result = np.empty_like(vector)
        for node, indices in self.indices.items():
            local = vector[indices]
            space = self.restriction[node]
            if space is None:
                result[indices] = coefficient_product @ local % self.prime
            else:
                expanded = coefficient_product @ space.basis @ local % self.prime
                result[indices] = space.coordinates(expanded)
                assert np.array_equal(space.basis @ result[indices] % self.prime, expanded)
        return result

    def residual_vector(self, combination_basis):
        """Intersect with the exact Hecke kernels, then normalize over F_49."""
        prime = self.prime
        assert prime == 7
        keys = list(TARGET)
        if "19" in self.operators:
            keys.append("19")

        def intersection(basis, shifts):
            rr, pivots = rref(np.vstack(shifts), prime)
            free = [j for j in range(rr.shape[1]) if j not in pivots]
            return (basis[:, free] - basis[:, pivots] @ rr[:len(pivots), free]) % prime

        shifts = [self.apply_shift(key, combination_basis) for key in TARGET]
        common_basis = intersection(combination_basis, shifts)
        assert common_basis.shape[1] % 2 == 0
        joint_3_5 = common_basis.shape[1]//2
        if "19" in self.operators:
            shifted_19 = self.apply_shift("19", common_basis)
            common_basis = intersection(common_basis, [shifted_19])
        assert all(not np.any(self.apply_shift(key, common_basis)) for key in keys)
        assert common_basis.shape[1] % 2 == 0
        joint = common_basis.shape[1]//2
        record = {"T3_T5_nullity": joint_3_5, "joint_nullity": joint,
                  "operators_checked": keys}
        if joint != 1:
            return record
        vector = common_basis[:, 0]
        location, (a, b) = self.first_coefficient(vector)
        denominator = pow(int(a*a - 3*b*b), -1, prime)
        generator_vector = self.multiply_by_generator(vector)
        assert len(rref(np.column_stack([vector, generator_vector]), prime)[1]) == 2
        normalized = (a*vector - b*generator_vector)*denominator % prime
        norm_location, coefficient = self.first_coefficient(normalized)
        assert norm_location == location and tuple(coefficient) == (1, 0)
        assert all(not np.any(self.apply_shift(key, normalized[:, None])) for key in keys)
        record.update({
            "first_nonzero_full_coefficient": {
                "midpoint_index": location[0],
                "dyadic_pair_indices": DYADIC_PAIRS[location[1]],
                "tame_pair": self.tame.pairs[location[2]],
                "value_in_basis_1_sqrt3": [1, 0],
            },
            "encoding": "base64 row-ordered uint8 F7 coordinates in the reduced block",
            "vector": base64.b64encode(normalized.astype(np.uint8)).decode("ascii"),
        })
        return record


def exact_rank(helper, matrices, prime, kernel=False):
    matrices = tuple(matrices)
    width = matrices[0].shape[1]
    assert all(m.shape[1] == width and m.dtype == np.uint8 for m in matrices)
    with tempfile.TemporaryFile() as stream:
        for matrix in matrices:
            matrix.tofile(stream)
        stream.seek(0)
        command = [helper, str(prime), str(sum(m.shape[0] for m in matrices)), str(width)]
        if kernel:
            command.append("--kernel")
        output = subprocess.check_output(command, stdin=stream, text=True)
    rank, *entries = output.split()
    rank = int(rank)
    if not kernel:
        assert not entries
        return rank, None
    basis = np.array(entries, dtype=np.int64).reshape(width, width-rank) % prime
    assert len(rref(basis, prime)[1]) == width-rank
    for matrix in matrices:
        for first in range(0, matrix.shape[0], 256):
            assert not np.any(gemm(matrix[first:first+256], basis, prime))
    return rank, basis


def certificate(args):
    prime = args.prime
    assert 3 < prime < 256 and all(prime % d for d in range(2, isqrt(prime)+1))
    root = None if args.residual else args.root % prime
    assert (prime == 7 if root is None else root**2 % prime == 3)
    assert args.weight % prime != 0
    transport_raw = args.transport.read_bytes()
    transport = json.loads(transport_raw)
    operators = transport["operators"]
    assert transport["q"] == 349 and len(transport["nodes"]) == 29
    required = [("3", 4), ("5", 6), ("F", 1)]
    supplement_raw = None
    if args.transport19:
        supplement_raw = args.transport19.read_bytes()
        supplement = json.loads(supplement_raw)
        assert supplement["baseline_sha256"] == hashlib.sha256(transport_raw).hexdigest()
        operators["19"] = supplement["operators"]["19"]
        required.append(("19", 20))
    for key, length in required:
        assert len(operators[key]) == 29
        assert all(len(row) == length and all(0 <= edge["target"] < 29 for edge in row)
                   for row in operators[key])
    tame = TameAction(args.type, prime, root)
    records = []
    target_projector = type_projector(args.dyadic_type, prime)
    for signs, dyadic in dyadic_spaces(prime).items():
        if args.block is not None and tuple(args.block) != signs:
            continue
        block = BrandtBlock(operators, dyadic, tame, prime)
        if args.stacked:
            matrices = [block.shifted_sum({key: 1}) for key in TARGET]
        else:
            matrices = [block.shifted_sum({"3": 1, "5": args.weight})]
        target_block = np.array_equal(target_projector @ dyadic.basis % prime, dyadic.basis)
        rank, kernel_basis = exact_rank(args.rank_helper, matrices, prime,
                                       kernel=args.eigenvector and target_block)
        degree = tame.residue_degree
        assert rank % degree == 0
        row = {"dyadic_signs": signs, "dimension": block.dimension//degree,
               "rank": rank//degree, "nullity": (block.dimension-rank)//degree,
               "matrix_sha256": [hashlib.sha256(matrix).hexdigest() for matrix in matrices],
               "matches_dyadic_type": target_block}
        print(row, flush=True)
        if kernel_basis is not None:
            row["residual_eigenvector"] = block.residual_vector(kernel_basis)
        records.append(row)
    assert records
    if args.block is None:
        assert sum(row["matches_dyadic_type"] for row in records) == 1
    if args.eigenvector:
        assert sum("residual_eigenvector" in row for row in records) == 1
    return {
        "prime": prime,
        "residue_degree": tame.residue_degree,
        "coefficient_embedding": {"sqrt3": root, "47_type_exponent": 5},
        "target_eigenvalues": TARGET,
        "rank_mode": "stacked" if args.stacked else "linear_combination",
        "weight_T5": None if args.stacked else args.weight,
        "transport_sha256": hashlib.sha256(transport_raw).hexdigest(),
        **({"transport_19_sha256": hashlib.sha256(supplement_raw).hexdigest()}
           if supplement_raw is not None else {}),
        "projector_sha256": hashlib.sha256(args.type.read_bytes()).hexdigest(),
        "dyadic_type_sha256": hashlib.sha256(args.dyadic_type.read_bytes()).hexdigest(),
        "blocks": records,
        "total_nullity": sum(row["nullity"] for row in records),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transport", type=Path, default=HERE/"fricke_seed_toric_transport.json")
    parser.add_argument("--transport19", type=Path)
    parser.add_argument("--type", type=Path, default=HERE/"fricke_seed_toric_type.json")
    parser.add_argument("--dyadic-type", type=Path, default=HERE/"fricke_seed_toric_dyadic.json")
    parser.add_argument("--prime", type=int)
    parser.add_argument("--residual", action="store_true", help="use F_49 via F_7")
    parser.add_argument("--root", type=int, default=4)
    parser.add_argument("--weight", type=int, default=1)
    parser.add_argument("--block", type=int, nargs=2)
    parser.add_argument("--stacked", action="store_true")
    parser.add_argument("--eigenvector", action="store_true",
                        help="compute the simultaneous residual eigenvector on the dyadic type")
    parser.add_argument("--rank-helper", type=Path, required=True)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--write", type=Path)
    output.add_argument("--check", type=Path)
    args = parser.parse_args()
    args.rank_helper = args.rank_helper.resolve()
    if args.eigenvector and not args.residual:
        parser.error("--eigenvector requires --residual")
    if args.transport19 and not args.eigenvector:
        parser.error("--transport19 requires --eigenvector")
    if args.residual:
        if args.prime not in (None, 7):
            parser.error("--residual requires prime 7")
        args.prime = 7
    elif args.prime is None:
        args.prime = 13
    result = certificate(args)
    content = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.write:
        args.write.write_text(content)
    if args.check and args.check.read_text() != content:
        raise ValueError("Hecke rank certificate differs from replay")
    print(content, end="")


if __name__ == "__main__":
    main()
