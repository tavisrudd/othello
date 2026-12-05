import sys


with open(sys.argv[1], encoding="utf-8") as source:
    rows = [tuple(map(int, line.split())) for line in source]

p = 7
r = p**3
assert [degree for degree, _, _ in rows] == list(range(1, 7))
traces = [-smooth - 1 - (-1)**degree for degree, _, smooth in rows]
coefficients = [1]
for k in range(1, 7):
    numerator = -sum(coefficients[k - j] * traces[j - 1] for j in range(1, k + 1))
    coefficient, remainder = divmod(numerator, k)
    assert remainder == 0
    coefficients.append(coefficient)

assert coefficients[4] != 0
sign, remainder = divmod(coefficients[6], r**2 * coefficients[4])
assert remainder == 0 and sign == -1
for j in range(7, 11):
    coefficients.append(sign * r**(2*j - 10) * coefficients[10 - j])

# Divide by X²-r² in descending coefficient order.
octic = []
for j in range(9):
    low_term = 0 if j < 2 else r**2 * octic[j - 2]
    octic.append(coefficients[j] + low_term)
assert coefficients[-2:] == [-r**2 * term for term in octic[-2:]]


def valuation(integer):
    result = 0
    while integer % p == 0:
        integer //= p
        result += 1
    return result


valuations = [valuation(c) for c in octic]
slopes = [right - left for left, right in zip(valuations, valuations[1:])]
assert slopes == sorted(slopes)
assert slopes == [0, 0, 1, 2, 4, 5, 6, 6]
print("Frobenius traces:", *traces)
print("Characteristic coefficients, descending:", *coefficients)
print("Determinant sign:", sign)
print("Octic coefficients, descending:", *octic)
print("Octic slopes:", *slopes)
