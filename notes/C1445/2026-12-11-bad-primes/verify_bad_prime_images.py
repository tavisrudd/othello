from collections import deque

W = ((1, 0), (0, 1), (-2, -2), (3, 2), (-2, -1))
R = ((0, 0), (0, 0), (1, 0), (0, 1), (-1, -1))
L = ((0, 5), (-2, 0), (3, -3), (-4, 6), (5, -10))
I = (1, 0, 0, 1, 0, 0, 0, 0)


def generators(p):
    return tuple(
        tuple(v % p for v in (1+x*l, x*m, y*l, 1+y*m, a*l, a*m, b*l, b*m))
        for (x, y), (a, b), (l, m) in zip(W, R, L)
    )


def mul(X, Y, p):
    a, b, c, d, e, f, g, h = X
    A, B, C, D, E, F, G, H = Y
    return tuple(v % p for v in (
        a*A+b*C, a*B+b*D, c*A+d*C, c*B+d*D,
        e*A+f*C+E, e*B+f*D+F, g*A+h*C+G, g*B+h*D+H,
    ))


def image(p):
    gs = generators(p)
    seen = {I}
    todo = deque([I])
    while todo:
        x = todo.popleft()
        for y in gs:
            xy = mul(x, y, p)
            if xy not in seen:
                seen.add(xy)
                todo.append(xy)
    return seen


def check(p, expected, expected_kernel):
    G = image(p)
    K = [x for x in G if x[:4] == I[:4]]
    assert (len(G), len(K)) == (expected, expected_kernel)
    for a, b, c, d, e, f, g, h in G:
        if p == 2:
            assert (g-c) % 2 == (h-d+1) % 2 == 0
        if p == 5:
            assert (e+g-2*(a-1)) % 5 == (f+h-2*b) % 5 == 0
    full = p**4 * p * (p*p-1)
    print(f'p={p}: image={len(G)}, full={full}, kernel={len(K)}, index={full//len(G)}')


if __name__ == '__main__':
    for args in ((2, 24, 4), (3, 1944, 81), (5, 3000, 25)):
        check(*args)
    A, B, C, D, E = generators(5)
    word = I
    for g in (B, B, B, B, D, B, C, C):
        word = mul(word, g, 5)
    assert word == (1, 0, 0, 1, 1, 4, 4, 1)
    print('B0^4 D B0 C^2 mod 5:', word)
