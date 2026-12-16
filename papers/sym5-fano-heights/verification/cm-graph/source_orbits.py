from sage.all import PolynomialRing, matrix
def edge_image(s, line, curve):
    """Evaluate the oriented conic edge on a line transverse to this chart."""
    field = s.parent()
    v = PolynomialRing(field, "v").gen()
    t = 6 / (s-1)
    m = t**2 + 3*t + 9
    a, b = (-3*v-t-3)/m, ((t+3)*v+t)/m
    f = -t*(a**3+a*a*b-2*a*b*b-b**3) + 3*a*b*(a+b) - (3*a-t*b)*v/t**2
    assert f.degree() == 3 and f[0] and f.discriminant()
    rows = []
    for coords in line:
        a = (coords[0]+coords[1])/2
        b = (coords[2]+coords[3])/2
        rows.append([t*a+(t+3)*b, -(t+3)*a-3*b, t*(coords[0]-coords[1])/2,
                     (coords[2]-coords[3])/2, (coords[4]-coords[5])/2])
    forms = matrix(field, rows)
    forms = forms[:, :2].inverse()*forms
    q, y, w = [v*forms[0, i]+forms[1, i] for i in (2, 3, 4)]
    intersection = q*q-v
    assert intersection.degree() == 2
    chord = (w+q*y) % intersection
    assert (chord**2-f) % intersection == 0
    third = (chord[1]**2-f[2])/f[3] + intersection[1]/intersection[2]
    scale = 18*(s*s+3)/(s-1)
    return curve(scale**2*(f[3]*third+f[2]/3), -scale**3*f[3]*chord(third))
