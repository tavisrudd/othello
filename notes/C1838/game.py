"""Residual cap games over prime fields, with projectively invariant reply features.

A position is an arc containing both axis points at infinity. Once the menu is
small, only the legal cells matter: which pairs and triples can be played together.
"""

from itertools import combinations


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m -= b


def collinear(q, a, b, c):
    return ((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) % q == 0


def legal_after(q, arc, cells, new):
    """Cells still legal when new joins arc, by heredity from a legal list."""
    return [
        c
        for c in cells
        if c[0] != new[0]
        and c[1] != new[1]
        and not any(collinear(q, p, new, c) for p in arc)
    ]


class Residual:
    """The game on a legal menu. A state is (cells played, cells still legal)."""

    def __init__(self, q, arc, cells):
        self.q, self.arc, self.cells = q, tuple(arc), tuple(cells)
        m = len(cells)
        self.full = (1 << m) - 1
        self.pair = [0] * m
        self.line = [[0] * m for _ in range(m)]
        for i in range(m):
            kept = set(legal_after(q, arc, cells, cells[i]))
            self.pair[i] = sum(1 << j for j in range(m) if cells[j] in kept)
        for i, j in combinations(range(m), 2):
            mask = sum(
                1 << k for k in range(m) if collinear(q, cells[i], cells[j], cells[k])
            )
            self.line[i][j] = self.line[j][i] = mask
        self.value = {}
        self.seen = {}

    def step(self, state, x):
        played, menu = state
        menu &= self.pair[x]
        for p in bits(played):
            menu &= ~self.line[p][x]
        return played | 1 << x, menu

    def loses(self, state):
        """True when the player to move loses (a P position)."""
        v = self.value.get(state)
        if v is None:
            v = not any(self.loses(self.step(state, x)) for x in bits(state[1]))
            self.value[state] = v
        return v

    def features(self, state):
        """Invariants of a position left to the opponent. None looks up a winner."""
        if state in self.seen:
            return self.seen[state]
        menu = state[1]
        after = {x: self.step(state, x)[1] for x in bits(menu)}
        n = menu.bit_count()
        degrees = [m.bit_count() for m in after.values()]
        edges = sum(degrees) // 2
        lines = {}
        for x, y in combinations(after, 2):
            if after[x] >> y & 1:
                on = self.line[x][y] & menu
                lines[on] = on.bit_count()
        triples = (
            sum(
                (after[x] & after[y] & ~self.line[x][y]).bit_count()
                for x in after
                for y in bits(after[x])
            )
            // 6
        )
        unguarded = sum(
            all(self.step(self.step(state, x), y)[1] for y in bits(after[x]))
            for x in after
        )
        out = {
            "cells": n,
            "cells odd": n % 2,
            "pairs": edges,
            "pairs odd": edges % 2,
            "triples": triples,
            "triples odd": triples % 2,
            "isolated": degrees.count(0),
            "isolated any": int(0 in degrees),
            "degree max": max(degrees, default=0),
            "degree min": min(degrees, default=0),
            "odd degrees": sum(d % 2 for d in degrees),
            "even degrees": sum(d % 2 == 0 for d in degrees),
            "conflicts": n * (n - 1) // 2 - edges,
            "overload": sum(max(0, k - 2) for k in lines.values()),
            "longest line": max(lines.values(), default=0),
            "unguarded": unguarded,
            "unguarded any": int(unguarded > 0),
        }
        self.seen[state] = out
        return out


def start(q, moves):
    """The residual game after the given affine moves."""
    arc, cells = [], [(x, y) for x in range(q) for y in range(q)]
    for new in moves:
        assert new in cells
        cells = legal_after(q, arc, cells, new)
        arc.append(new)
    return Residual(q, arc, cells)


def parents():
    """The two order-23 parents of C1836."""
    return [
        start(23, [divmod(p, 23) for p in s])
        for s in (
            (0, 24, 58, 77, 98, 237, 333, 410),
            (0, 24, 58, 77, 237, 410, 423, 496),
        )
    ]
