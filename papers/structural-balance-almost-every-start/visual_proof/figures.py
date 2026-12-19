"""Write triad.tex and solid.tex, the two computed figures of the visual guide.

Replay from this directory: uv run --no-project --with numpy python figures.py
No random numbers are used.
"""
import numpy as np

CORNERS = [np.array(v, float) for v in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
AXES = np.eye(3)


def unit(v):
    return np.asarray(v, float) / np.linalg.norm(v)


def arc(p, q, m=40):
    """Great-circle arc from p to q."""
    w = np.arccos(np.clip(p @ q, -1, 1))
    t = np.linspace(0, 1, m)[:, None]
    return (np.sin((1 - t) * w) * p + np.sin(t * w) * q) / np.sin(w)


def path(points):
    return "--".join(f"({x:.3f},{y:.3f})" for x, y in points)


def field(p):
    w = np.array([p[1] * p[2], p[0] * p[2], p[0] * p[1]])
    return w - (p @ w) * p


def orbit(p, stop=0.12, dt=0.01):
    """Runge-Kutta orbit, ended near its balanced limit."""
    out = [p]
    for _ in range(4000):
        a = field(p)
        b = field(p + dt / 2 * a)
        c = field(p + dt / 2 * b)
        d = field(p + dt * c)
        p = unit(p + dt / 6 * (a + 2 * b + 2 * c + d))
        out.append(p)
        if np.abs(np.abs(p) - 3**-0.5).max() < stop and p.prod() > 0:
            break
    return out[::4] + [out[-1]]


def triad():
    """Directions of (x,y,z) in stereographic projection, all friendly at the centre."""
    R = 2.45
    centre, e, f = unit((1, 1, 1)), unit((1, -1, 0)), unit((1, 1, -2))
    proj = lambda p: np.array([p @ e, p @ f]) / (1 + p @ centre)
    flat = lambda pts: path(map(proj, pts))
    sources = [unit(v) for v in [(-1, 1, 1), (1, -1, 1), (1, 1, -1)]]
    out = [rf"\begin{{scope}}\clip (0,0) circle ({R});", rf"\fill[red!13] (0,0) circle ({R});"]
    for s in CORNERS:
        v = [s[i] * AXES[i] for i in range(3)]
        out.append(rf"\fill[white] {flat(np.vstack([arc(v[0], v[1]), arc(v[1], v[2]), arc(v[2], v[0])]))}--cycle;")
    for i in range(3):
        j, k = [m for m in range(3) if m != i]
        for piece in (arc(sources[j], AXES[i]), arc(AXES[i], sources[k])):
            out.append(rf"\draw[line width=1.2pt] {flat(piece)};")
        a = proj(sources[i])
        out.append(rf"\draw[line width=1.2pt] {path([a, R * a / np.linalg.norm(a)])};")
    starts = []
    for i in range(3):
        j, k = [m for m in range(3) if m != i]
        for sign, tilt in [(1, .6), (1, -.6), (-1, .45), (-1, -.45)]:
            starts.append(unit(sources[i] + .13 * (sign * centre + tilt * (AXES[j] - AXES[k]))))
        for tilt in (-.5, 0., .5):
            a = -unit(proj(sources[i]))
            u = np.array([[np.cos(tilt), -np.sin(tilt)], [np.sin(tilt), np.cos(tilt)]]) @ a * (R - .04)
            starts.append((u[0] * e + u[1] * f) * 2 / (1 + u @ u) + (1 - u @ u) / (1 + u @ u) * centre)
    for p in starts:
        o = orbit(p)
        m = max(2, int(.55 * len(o)))
        out.append(rf"\draw[secondary,line width=.5pt,-{{Stealth[length=3.8pt]}}] {flat(o[:m])};")
        out.append(rf"\draw[secondary,line width=.5pt] {flat(o[m - 1:])};")
    out.append(r"\end{scope}")
    out.append(rf"\draw[secondary,line width=.6pt] (0,0) circle ({R});")
    for n, s in enumerate(CORNERS):
        x, y = proj(unit(s))
        out.append(rf"\fill[blue] ({x:.3f},{y:.3f}) circle (3pt); \coordinate (sink{n}) at ({x:.3f},{y:.3f});")
    for p in sources:
        x, y = proj(p)
        out.append(rf"\draw[red,fill=white,line width=1.1pt] ({x:.3f},{y:.3f}) circle (3pt);")
    for m, p in enumerate(list(AXES) + list(-AXES)):
        x, y = proj(p)
        out.append(rf"\draw[gold,fill=white,line width=1.1pt] ({x:.3f},{y:.3f}) +(-2.8pt,-2.8pt) rectangle +(2.8pt,2.8pt); \coordinate (pass{m}) at ({x:.3f},{y:.3f});")
    return out


def solid(t=.4, yaw=.55, tilt=.42):
    """The set det C >= 0 of 3 by 3 correlation matrices and a sphere inside it."""
    a, b, c, s = np.cos(yaw), np.sin(yaw), np.cos(tilt), np.sin(tilt)
    V = np.array([[a, b, 0], [b * s, -a * s, c], [-b * c, a * c, s]])
    look = lambda v: V @ np.asarray(v, float)
    g = np.linspace(0, 2 * np.pi, 361)
    cloud = [look((np.cos(x), np.cos(y), np.cos(x + y)))[:2] for x in g[:181:2] for y in g[::2]]
    # The solid is convex, so its outline is the hull of the projected surface.
    pts = sorted(map(tuple, np.round(cloud, 6)))
    def half(q):
        h = []
        for p in q:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0:
                h.pop()
            h.append(p)
        return h[:-1]
    out = [rf"\fill[ink!7] {path(half(pts) + half(pts[::-1]))}--cycle;"]
    curves = []
    for i in range(4):
        for j in range(i):
            u = np.linspace(.002, .998, 80)[:, None]
            curves.append((CORNERS[i] * (1 - u) + CORNERS[j] * u, "line width=1pt"))
    for w in (np.pi / 4, np.pi / 2, 3 * np.pi / 4):
        for f in (lambda q: (np.cos(w), np.cos(q), np.cos(w + q)), lambda q: (np.cos(q), np.cos(w), np.cos(w + q)),
                  lambda q: (np.cos(q), np.cos(w - q), np.cos(w))):
            curves.append((np.array([f(q) for q in g[::3]]), "line width=.35pt"))
    def facing(v):  # depth of the outward normal, minus the gradient of the determinant
        x, y, z = v
        return look((x - y * z, y - z * x, z - x * y))[2] >= 0
    def draw(front):
        for pts3, style in curves:
            run = []
            for v in list(pts3) + [None]:
                if v is not None and facing(v) == front:
                    run.append(look(v)[:2])
                else:
                    if len(run) > 1:
                        out.append(rf"\draw[{'secondary' if front else 'secondary!35'},{style}] {path(run)};")
                    run = []
    draw(False)
    rho = t * 3**.5
    out.append(rf"\fill[white] (0,0) circle ({rho:.4f});")
    # Octants with negative product, cut off at the visible rim.
    for sgn in [-v for v in CORNERS]:
        v = [sgn[i] * AXES[i] for i in range(3)]
        loop = [look(p) for p in np.vstack([arc(v[0], v[1], 120)[:-1], arc(v[1], v[2], 120)[:-1], arc(v[2], v[0], 120)[:-1]])]
        seen = [p[2] >= 0 for p in loop]
        if not any(seen):
            continue
        if not all(seen):
            k = next(i for i in range(len(loop)) if seen[i] and not seen[i - 1])
            loop, seen = loop[k:] + loop[:k], seen[k:] + seen[:k]
        poly = [p[:2] for p, q in zip(loop, seen) if q]
        if not all(seen):
            x0, x1 = np.arctan2(*poly[-1][::-1]), np.arctan2(*poly[0][::-1])
            d = (x1 - x0 + np.pi) % (2 * np.pi) - np.pi
            poly += [np.array([np.cos(x0 + d * u), np.sin(x0 + d * u)]) for u in np.linspace(0, 1, 20)]
        out.append(rf"\fill[red!16] {path(rho * np.array(poly))}--cycle;")
    out.append(rf"\draw[ink,line width=.7pt] (0,0) circle ({rho:.4f});")
    sources = [unit(-v) for v in CORNERS]
    for i in range(3):
        for s1 in (1, -1):
            near = [q for q in sources if q[i] * s1 > 0]
            e = s1 * AXES[i]
            for q in near:
                # only the arcs on which the two other entries have product of sign -s1
                run = [rho * look(p)[:2] for p in arc(e, q, 60) if look(p)[2] >= 0]
                if len(run) > 1:
                    out.append(rf"\draw[ink,line width=1.1pt] {path(run)};")
    draw(True)
    start = unit((-.5, .3, .81))
    o = [rho * look(p) for p in orbit(start, stop=.004)]
    out.append(rf"\draw[red,line width=1.5pt,-{{Stealth[length=5pt]}}] {path(p[:2] for p in o)};")
    for i in range(3):
        for s1 in (1, -1):
            p = look(s1 * AXES[i])
            if p[2] > 0:
                x, y = rho * p[:2]
                out.append(rf"\draw[gold,fill=white,line width=1.1pt] ({x:.4f},{y:.4f}) +(-2.8pt,-2.8pt) rectangle +(2.8pt,2.8pt);")
    for s1, v in [(1, c) for c in CORNERS] + [(-1, -c) for c in CORNERS]:
        p = look(unit(v))
        if p[2] > 0:
            x, y = rho * p[:2]
            out.append(rf"\fill[blue] ({x:.4f},{y:.4f}) circle (3pt);" if s1 > 0 else
                       rf"\draw[red,fill=white,line width=1.1pt] ({x:.4f},{y:.4f}) circle (3pt);")
    x, y = o[0][:2]
    out.append(rf"\draw[red,line width=1.6pt] ({x:.4f},{y:.4f}) +(-3pt,-3pt)--+(3pt,3pt) +(-3pt,3pt)--+(3pt,-3pt);")
    for n, v in enumerate(CORNERS):
        x, y, z = look(v)
        out.append(rf"\fill[{'ink' if z > 0 else 'secondary!45'}] ({x:.4f},{y:.4f}) circle (2.4pt); \coordinate (corner{n}) at ({x:.4f},{y:.4f});")
    return out


for name, lines in (("triad", triad()), ("solid", solid())):
    with open(name + ".tex", "w") as handle:
        handle.write("% Generated by figures.py\n" + "\n".join(lines) + "\n")
