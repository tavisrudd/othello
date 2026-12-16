from pathlib import Path
import subprocess
HERE = Path(__file__).resolve().parent
from elliptic_trace import class_counts, elliptic_traces, root_coefficients
def run(command, source):
    result = subprocess.run(command, input=source, text=True, capture_output=True, check=True)
    if result.stderr:
        raise RuntimeError(result.stderr)
    return result.stdout


def jacobian_dimensions(singular, p, t):
    source = f"""
ring R = {p},(a,b,x,y,w),dp;
number t = {t};
poly C = t*(a^3+a^2*b-2*a*b^2-b^3)-3*a*b*(a+b)+(3*a-t*b)*x^2;
poly Q = (t*a+(t+3)*b)*(-(t+3)*a-3*b)-t^2*x^2;
poly F = C+(t*a+(t+3)*b)*y^2-((t+3)*a+3*b)*w^2+2*t*x*y*w;
print(dim(std(jacob(F))));
ideal J = ideal(diff(C,a),diff(C,b),diff(C,x),y,w);
print(dim(std(J)));
matrix M = jacob(ideal(C,Q));
ideal N = C,Q,y,w,minor(M,2);
print(dim(std(N)));
quit;
"""
    dimensions = list(map(int, run([singular, "-q"], source).split()))
    if dimensions != [0, 0, 0]:
        raise ValueError(f"singular or nontransverse models at p={p}, t={t}: {dimensions}")
    return dict(zip(("threefold", "discriminant_cubic", "nontransverse_intersection"), dimensions))


def quotient_coefficients(p, z):
    d = z - 5
    return (-27*d**2*(z+27)*(z+243) % p,
            54*d**3*(z+27)*(z*z-486*z-19683) % p)


def check_transports(p, params, models):
    for source, z in params.items():
        a4, a6 = models[f"{source}_root"]
        kernel_x = 3*(z-5)*(z+27) % p
        division_polynomial = (
            3*kernel_x**4 + 6*a4*kernel_x**2 + 12*a6*kernel_x - a4**2
        )
        if division_polynomial % p != 0:
            raise ValueError("invalid three-isogeny kernel")
        expected = ((a4 - 10*(3*kernel_x**2 + a4)) % p,
                    (a6 - 14*(5*kernel_x**3 + 3*a4*kernel_x + 2*a6)) % p)
        if expected != models[f"{source}_quotient"]:
            raise ValueError("Vélu quotient disagrees with the specified model")
    scale = 9*pow(2*params["z"], -1, p) % p
    a4, a6 = models["z_quotient"]
    if (scale**4*a4 % p, scale**6*a6 % p) != models["w_root"]:
        raise ValueError("reciprocal scaling gives the wrong root model")
