"""Reconstruct the graded divisor products on the (3,3,2) block at seven."""
import json

from residue_products import MODELS, hodge_rank, matrix_blocks


PRIME = 7
PROFILE = (3, 3, 2)


def check_uniformizer_multiplication():
    """Check all coefficients against the integer Eisenstein power basis."""
    powers = [[int(i == j) for i in range(6)] for j in range(6)]
    for _ in range(6, 16):
        leading = powers[-1][-1]
        coefficients = [0] + powers[-1][:-1]
        # u^6 + 7u^4 + 14u^2 + 7 = 0.
        coefficients[0] -= 7 * leading
        coefficients[2] -= 14 * leading
        coefficients[4] -= 7 * leading
        powers.append(coefficients)
    if any(
        ((-1)**b * (powers[a + b + t][5] - (a + b + t == 5))) % PRIME
        for a in range(6) for b in range(6) for t in range(6)
    ):
        raise ValueError("residual coefficient disagrees with the Eisenstein model")


def rank_mod_seven(columns):
    """Reduce sparse columns in the ascending exterior-word order."""
    pivots = {}
    for column in columns:
        residual = {row: value % PRIME for row, value in column.items() if value % PRIME}
        while residual:
            row = min(residual)
            value = residual[row]
            if row not in pivots:
                inverse = pow(value, -1, PRIME)
                pivots[row] = {i: x * inverse % PRIME for i, x in residual.items()}
                break
            for i, x in pivots[row].items():
                entry = (residual.get(i, 0) - value * x) % PRIME
                if entry:
                    residual[i] = entry
                else:
                    residual.pop(i, None)
    return len(pivots)


def certificate():
    check_uniformizer_multiplication()
    blocks = matrix_blocks(MODELS["cubic-real-ramified"], PROFILE)
    grades = [
        {"exponent": key[-1], "products": len(blocks[key]), "rank": rank_mod_seven(blocks[key])}
        for key in sorted(blocks)
    ]
    target = hodge_rank(PROFILE)
    rank = sum(grade["rank"] for grade in grades)
    if rank != target:
        raise ValueError(f"rank {rank} falls short of Hodge rank {target}")
    return {"prime": PRIME, "profile": PROFILE, "target": target, "grades": grades, "rank": rank}


if __name__ == "__main__":
    print(json.dumps(certificate(), sort_keys=True, separators=(",", ":")))
