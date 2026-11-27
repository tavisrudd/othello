"""Symbolic analysis of the 9-clique in G^(2)_6(F) on X(3,6)(F) over Q(i) and arbitrary fields."""
import sympy as sp

def det3(u, v, w):
    return (u[0]*(v[1]*w[2] - v[2]*w[1])
          - u[1]*(v[0]*w[2] - v[2]*w[0])
          + u[2]*(v[0]*w[1] - v[1]*w[0]))

def norm_P2(pts):
    """Normalize >=4 points in P^2 so first 4 become e1,e2,e3,[1,1,1]."""
    p0, p1, p2, p3 = pts[0], pts[1], pts[2], pts[3]
    c0 = det3(p3, p1, p2)
    c1 = det3(p0, p3, p2)
    c2 = det3(p0, p1, p3)
    out = []
    for v in pts[4:]:
        x = sp.cancel(det3(v, p1, p2) / c0)
        y = sp.cancel(det3(p0, v, p2) / c1)
        z = sp.cancel(det3(p0, p1, v) / c2)
        out.append((sp.cancel(x / z), sp.cancel(y / z)))
    return tuple(out)

def forget_coords(p4, p5):
    """Return the 6 forgetful-map coordinates pi_0..pi_5 in X(3,5) for (e1,e2,e3,1,p4,p5)."""
    pts = [(1,0,0), (0,1,0), (0,0,1), (1,1,1), (p4[0], p4[1], 1), (p5[0], p5[1], 1)]
    return [norm_P2(pts[:i] + pts[i+1:])[0] for i in range(6)]

def legal_X36(p4, p5):
    pts = [(1,0,0), (0,1,0), (0,0,1), (1,1,1), (p4[0], p4[1], 1), (p5[0], p5[1], 1)]
    for i in range(6):
        for j in range(i+1, 6):
            for k in range(j+1, 6):
                if sp.simplify(det3(pts[i], pts[j], pts[k])) == 0:
                    return False
    return True

# Given u = (p4, p5), and v2 = (p4, q5) in L_5(u), for each k in {0,1,2,3},
# there is a UNIQUE point q4^(k) such that (q4^(k), p5) in L_4(u) agrees with (p4, q5) on pi_k!
# Let's compute the exact closed form of q4^(k) as a function of (p4, p5, q5)!
def diag_partner_L4(p4, p5, q5, k):
    """Find unique q4 in P^2 such that pi_k(q4, p5) == pi_k(p4, q5).
    Points of u: [e1, e2, e3, 1, p4, p5].
    For (q4, p5) and (p4, q5) to agree on pi_k (k in {0,1,2,3}), there is g in PGL(3)
    fixing the 3 points of {0,1,2,3}\{k}, mapping p5 -> q5, and mapping q4 -> p4!
    So q4 = g^{-1}(p4)!
    """
    pts = [(1,0,0), (0,1,0), (0,0,1), (1,1,1)]
    # Normalize the 3 fixed points {0,1,2,3}\{k} + p5 to standard frame, then g sends p5 -> q5!
    fixed = [pts[i] for i in range(4) if i != k]
    # Express p5, q5, p4 in basis `fixed`:
    def in_basis(v):
        return (det3(v, fixed[1], fixed[2]),
                det3(fixed[0], v, fixed[2]),
                det3(fixed[0], fixed[1], v))
    bp5 = in_basis((p5[0], p5[1], 1))
    bq5 = in_basis((q5[0], q5[1], 1))
    bp4 = in_basis((p4[0], p4[1], 1))
    # g scales basis coords by bq5[r]/bp5[r], so g^{-1} scales by bp5[r]/bq5[r]:
    bq4 = [sp.cancel(bp4[r] * bp5[r] / bq5[r]) for r in range(3)]
    # Reconstruct q4 = sum bq4[r] * fixed[r]:
    vec = [sum(bq4[r] * fixed[r][c] for r in range(3)) for c in range(3)]
    return (sp.cancel(vec[0] / vec[2]), sp.cancel(vec[1] / vec[2]))

# Test our Q(i) lift of the F_13 9-clique!
I = sp.I
# In F_13, I = 5:
# u = ((3, 11), (11, 3)) = (((1+I)/2, (1-I)/2), ((1-I)/2, (1+I)/2))
u_p4 = ((1 + I)/2, (1 - I)/2)
u_p5 = ((1 - I)/2, (1 + I)/2)
# Check B in F_13: (2, 5), (4, 8), (6, 10), (9, 12)
# Notice in F_13 (I=5):
# (2, 5) = (2, I)? Wait: let's just take a1 = (I, 1-I) in A, and compute its 4 partners in L_5(u)!
a1 = (I, 1 - I)
B_pts = [diag_partner_L4(u_p5, u_p4, a1, k) for k in range(4)]
# Wait: swapping roles of p4 and p5 gives partners of a1 in L_5(u)!
print("u_p4 =", u_p4, "u_p5 =", u_p5)
print("B_pts from a1=(I, 1-I):", B_pts)
# Now compute A_pts from B_pts[0]:
A_pts = [diag_partner_L4(u_p4, u_p5, B_pts[0], k) for k in range(4)]
print("A_pts from B_pts[0]:", A_pts)

# Check if {u} U {(a, u_p5) : a in A_pts} U {(u_p4, b) : b in B_pts} is a LEGAL 9-CLIQUE over Q(i)!
clique = [(u_p4, u_p5)] + [(a, u_p5) for a in A_pts] + [(u_p4, b) for b in B_pts]
all_legal = all(legal_X36(p, q) for (p, q) in clique)
coords = [forget_coords(p, q) for (p, q) in clique]
all_distinct = len(set(clique)) == 9
adj_ok = True
for i in range(9):
    for j in range(i+1, 9):
        shared = [c for c in range(6) if coords[i][c] == coords[j][c]]
        if len(shared) != 1:
            adj_ok = False
            print(f"FAIL pair ({i},{j}): shared={shared}")
print(f"Q(i) 9-CLIQUE: distinct={all_distinct}, all_legal={all_legal}, all_pairs_agree_on_1_coord={adj_ok}")

# Check if ANY 10th vertex in X(3,6)(Q(i)) can be added to this 9-clique!
# Any 10th vertex w must be in L_k(u) for some k in {0,1,2,3} (since L_4, L_5 already have 5 pts = max!).
# And w must be adjacent to a1 in L_4(u) AND b1 in L_5(u)!
# For each k in {0,1,2,3}, w in L_k(u) adjacent to a1 in L_4(u) has AT MOST 4 candidates (one per m != k, 4)!
# Let's enumerate ALL candidates w in L_k(u) adjacent to a1!
extra_10 = 0
for k in range(4):
    # w in L_k(u) means pi_k(w) = pi_k(u).
    # w adjacent to (a1, u_p5) via class m != k, 4:
    # By symmetry, compute in coordinates of u by permuting k to 5!
    # Wait: even simpler! In coordinates of (e1,e2,e3,1,p4,p5), w varies ONLY pts[k],
    # and we want pi_m(w) == pi_m(a1, u_p5) for m in {0,1,2,3,5}\{k}!
    pts_u = [(1,0,0), (0,1,0), (0,0,1), (1,1,1), (u_p4[0], u_p4[1], 1), (u_p5[0], u_p5[1], 1)]
    pts_a1 = [(1,0,0), (0,1,0), (0,0,1), (1,1,1), (a1[0], a1[1], 1), (u_p5[0], u_p5[1], 1)]
    for m in range(6):
        if m == k or m == 4: continue
        # g fixes {0..5}\{k, 4, m} (3 points!), maps pts_u[4] -> pts_a1[4], and maps w_k -> pts_u[k]!
        fixed = [pts_u[r] for r in range(6) if r not in (k, 4, m)]
        def in_b(v):
            return (det3(v, fixed[1], fixed[2]),
                    det3(fixed[0], v, fixed[2]),
                    det3(fixed[0], fixed[1], v))
        bu4 = in_b(pts_u[4]); ba4 = in_b(pts_a1[4]); buk = in_b(pts_u[k])
        if any(sp.simplify(x) == 0 for x in ba4): continue
        bwk = [sp.cancel(buk[r] * bu4[r] / ba4[r]) for r in range(3)]
        wk = tuple(sum(bwk[r] * fixed[r][c] for r in range(3)) for c in range(3))
        wpts = list(pts_u); wpts[k] = wk
        # check legality
        if any(sp.simplify(det3(wpts[i], wpts[j], wpts[l])) == 0
               for i in range(6) for j in range(i+1,6) for l in range(j+1,6)):
            continue
        wn = norm_P2(wpts)
        wcoords = forget_coords(wn[0], wn[1])
        if all(any(wcoords[c] == coords[j][c] for c in range(6)) for j in range(9)):
            extra_10 += 1
            print("FOUND 10th VERTEX:", wn)
print("Extra 10th vertices extending the Q(i) 9-clique:", extra_10)
