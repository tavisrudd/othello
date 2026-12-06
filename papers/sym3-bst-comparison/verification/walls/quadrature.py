"""Exact vertex quadrature for the prescribed piecewise-affine torus mesh.

Prints JSON with rational weights for vertices in [0, 4)^3. The input
arrangement is generated and clipped over Q; no floating-point operations
or numerical interpolation enter the weights.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cmp_to_key
from itertools import product
import json


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def clean(poly):
    out = []
    for p in poly:
        if not out or p != out[-1]:
            out.append(p)
    if len(out) > 1 and out[0] == out[-1]:
        out.pop()
    return out if len(set(out)) >= 3 else []


def cap_order(points, normal):
    # Project onto a coordinate plane on which this plane is nondegenerate.
    axis = next(i for i, x in enumerate(normal) if x)
    axes = [i for i in range(3) if i != axis]
    center = tuple(sum(p[i] for p in points)/len(points) for i in axes)

    def cmp(p, q):
        a = (p[axes[0]]-center[0], p[axes[1]]-center[1])
        b = (q[axes[0]]-center[0], q[axes[1]]-center[1])
        ha = 0 if a[1] > 0 or (a[1] == 0 and a[0] >= 0) else 1
        hb = 0 if b[1] > 0 or (b[1] == 0 and b[0] >= 0) else 1
        if ha != hb:
            return ha-hb
        turn = a[0]*b[1]-a[1]*b[0]
        return -1 if turn > 0 else 1 if turn < 0 else 0

    return sorted(points, key=cmp_to_key(cmp))


def clip(faces, normal, bound):
    """Intersect a convex face mesh with normal dot x <= bound."""
    vertices = {p for face in faces for p in face}
    distances = {p: dot(normal, p)-bound for p in vertices}
    if all(d <= 0 for d in distances.values()):
        return faces
    if all(d >= 0 for d in distances.values()):
        return []
    clipped, boundary = [], set()
    for face in faces:
        out = []
        for a, b in zip(face, face[1:]+face[:1]):
            da, db = distances[a], distances[b]
            if da <= 0:
                out.append(a)
                if da == 0:
                    boundary.add(a)
            if (da < 0 and db > 0) or (da > 0 and db < 0):
                t = da/(da-db)
                p = tuple(x+t*(y-x) for x, y in zip(a, b))
                out.append(p)
                boundary.add(p)
        out = clean(out)
        if out:
            clipped.append(out)
    if len(boundary) >= 3:
        clipped.append(cap_order(boundary, normal))
    return clipped


def cube():
    v = list(product((Q(0), Q(2)), repeat=3))
    # Each cyclic face ordering is sufficient; orientation is not used.
    return [[v[i] for i in face] for face in (
        (0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4),
        (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5))]


def tetra_volume(a, b, c, d):
    return abs(dot(sub(b, a), cross(sub(c, a), sub(d, a))))/6


def reference_weights():
    cells = [cube()]
    # Opposite normals describe the same planes. Endpoints only touch cube.
    for signs in product((-1, 1), repeat=3):
        if signs[0] != 1:
            continue
        lo = 2*sum(s for s in signs if s < 0)
        hi = 2*sum(s for s in signs if s > 0)
        for bound in range(lo+2, hi, 2):
            next_cells = []
            for cell in cells:
                for normal, b in ((signs, bound), (tuple(-s for s in signs), -bound)):
                    part = clip(cell, normal, Q(b))
                    if part:
                        next_cells.append(part)
            cells = next_cells

    weights = defaultdict(Q)
    for faces in cells:
        vertices = sorted({p for face in faces for p in face})
        center = tuple(sum(p[i] for p in vertices)/len(vertices) for i in range(3))
        for face in faces:
            for i in range(1, len(face)-1):
                a, b, c = face[0], face[i], face[i+1]
                vol = tetra_volume(center, a, b, c)
                # Integral of an affine function over a tetrahedron is its
                # volume times the average of its four vertex values. Express
                # the central value as the average over all cell vertices.
                for p in vertices:
                    weights[p] += vol/(4*len(vertices))
                for p in (a, b, c):
                    weights[p] += vol/4
    return weights, len(cells)


def torus_weights():
    reference, count = reference_weights()
    weights = defaultdict(Q)
    for shift in product((0, 2), repeat=3):
        for p, weight in reference.items():
            q = tuple((x+s) % 4 for x, s in zip(p, shift))
            weights[q] += weight/64
    return weights, count


def main():
    weights, cells = torus_weights()
    payload = {
        "reference_cells": cells,
        "weights": [
            {"vertex": [str(x) for x in point], "weight": str(weight)}
            for point, weight in sorted(weights.items()) if weight
        ],
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
