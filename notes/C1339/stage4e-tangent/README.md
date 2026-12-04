# The principal theta third jet selects the dyadic sheet

Over F31, the third jet of the descended principal theta section selects sheet 2 for both marked cubics. Sheet 1 matches the opposite signed cubic, and sheet 2 matches the specified signed cubic. This conclusion is conditional on the supplied six-axis quotient, its theta-group descent, and the q-star tangent identification described below. Two exact directions distinguish the two given sheets; they do not by themselves establish an identity of all cubic coefficients.

Use the standard label order (infinity, 0, 1, 2, 3, 4), not Paper B's reordered basis. With q_i = x_i - x_5, the cubic comparison first represents the six-label tangent vector by x_i = q_i - sum(q)/6 for i < 5 and x_5 = -sum(q)/6. It uses C_s = p3 + t g3, with s² = z, t = 6/(s - 1), and the orbit of {infinity, 0, 1} in g3. The opposite signed marking replaces s by -s. For the quotient source R⁴ × E, the local tangent vector c is the solution of q = 2 W diag(1,1,1,1,3)c. The final factor 3 is the differential of the dual 3-isogeny; common nonzero tangent rescaling does not change zero/nonzero tests.

The reported jet is that of the projected source section y_1 in the regular local frame, where y_1 is the first elliptic y-coordinate and local parameter is t_i = -x_i/y_i. The constant source section projects to zero for this odd principal theta. The other projected y-coordinates provide consistent proportionality controls. For each row all degrees below three vanish along the tested direction.

| Marking | q | C_s(q) | C_-s(q) | Sheet 1 cubic jet | Sheet 2 cubic jet |
|---|---|---:|---:|---:|---:|
| z, s = 12 | (1, 2, 4, 1, 6) | 10 | 0 | 0 | 23 |
| z, s = 12 | (1, 3, 6, 4, 4) | 0 | 8 | 7 | 0 |
| w, s = 10 | (1, 2, 1, 6, 2) | 0 | 8 | 9 | 0 |
| w, s = 10 | (1, 2, 2, 5, 6) | 30 | 0 | 0 | 21 |

All values are in F31. Thus sheet 1 is incompatible with the marked +s cubic and sheet 2 is incompatible with the -s cubic, assuming the two gluing candidates and q-star identification. Nonzero entries also show the tested projected section is not the zero section. This does not recover the sum-divisor section or its 243 coefficients.

The evaluator takes an exact copy of the finite-field theta-group descent code as descent_reference.py. The new jet code expands the Miller line factors through degree three in the elliptic local parameter, includes the contribution when a shifted torsion point is the origin, and computes the Frobenius trace. For a nonzero torsion point (x,y), the translation coordinates begin x + 2yt + (3x²+A)t² + 4xyt³ and y + (3x²+A)t + 6xyt² + (4y²+6x³+2Ax)t³. Full section-coordinate jets and directions appear in jet-output.txt. The local expansions were checked against direct formal expansion of the elliptic addition law; the projected y-coordinate jets have the same component ratios as generic-point evaluations. An independent implementation has not been run.

Replay from the Othello root:

    uv run --with sympy==1.14.0 --with python-flint==0.8.0 python notes/C1339/stage4e-tangent/jet.py

The saved output is deterministic for the selected library versions and field implementation. SHA256SUMS hashes the exact descent snapshot, script and output. The original descent code belongs to the separate stage4e-section work; this snapshot prevents its subsequent edits from changing the replay.
