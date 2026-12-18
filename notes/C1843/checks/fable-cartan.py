"""C1843 fable check: chordal members of the A5 cubic pencil are Cartan's
isoparametric cubic (det on traceless Sym_3(R)) pulled back by
x -> M(x) = sum_w x_w a_w a_w^T over the six icosahedral axes.
Checks: (i) tr M(x)^3 = alpha*s + beta*c with s=sum x^3, c=sum_{i<j<k} S_ij S_jk S_ki x_i x_j x_k,
ratio matching 5s +- 3 sqrt5 c; (ii) Cartan-Muenzner identities |grad F|^2 = 9|y|^4, Laplace F = 0
in an orthonormal frame; (iii) on the unit sphere F is exactly uniform (KS),
while the Segre cubic s is not; (iv) beta-family at n=3: t=cos(3phi) ~ Beta((b+1)/2,(b+1)/2)."""
import numpy as np, itertools, sympy as sp
from scipy import stats
rng = np.random.default_rng(0)
g = (1 + 5**.5) / 2
A = np.array([[0,1,g],[0,1,-g],[1,g,0],[1,-g,0],[g,0,1],[-g,0,1]]) / np.sqrt(1 + g*g)
G = A @ A.T; S = np.round(np.sqrt(5) * (G - np.eye(6)))
assert np.allclose(S @ S, 5 * np.eye(6))
def Mx(x): return np.einsum('...w,wi,wj->...ij', x, A, A)
def s_(x): return (x**3).sum(-1)
def c_(x):
    return sum(S[i,j]*S[j,k]*S[k,i]*x[..., i]*x[..., j]*x[..., k] for i,j,k in itertools.combinations(range(6),3))
X = rng.standard_normal((200000, 6)); X -= X.mean(1, keepdims=True); X /= np.linalg.norm(X, axis=1, keepdims=True)
M = Mx(X); F = np.einsum('nij,njk,nki->n', M, M, M)
co = np.linalg.lstsq(np.stack([s_(X[:50]), c_(X[:50])], 1), F[:50], rcond=None)[0]
print("tr M^3 = %.6f s + %.6f c ; beta/alpha = %.6f ; 3 sqrt5/5 = %.6f" % (co[0], co[1], co[1]/co[0], 3*5**.5/5))
print("fit residual", np.abs(co[0]*s_(X)+co[1]*c_(X)-F).max(), " tr M^2 / |x|^2 =", np.einsum('nij,nji->n', M, M)[:3])
# (ii) symbolic Cartan-Muenzner on traceless Sym_3 with orthonormal coordinates
y = sp.symbols('y1:6'); r2, r3, r6 = sp.sqrt(2), sp.sqrt(3), sp.sqrt(6)
Ms = sp.Matrix([[y[0]/r2 + y[1]/r6, y[2]/r2, y[3]/r2],
                [y[2]/r2, -y[0]/r2 + y[1]/r6, y[4]/r2],
                [y[3]/r2, y[4]/r2, -2*y[1]/r6]])
assert sp.simplify((Ms*Ms).trace() - sum(v*v for v in y)) == 0
Fs = sp.expand(3*sp.sqrt(6)/2 * 2 * Ms.det())   # normalised so max on unit sphere is 1
grad2 = sp.expand(sum(sp.diff(Fs, v)**2 for v in y)); lap = sp.expand(sum(sp.diff(Fs, v, 2) for v in y))
print("|grad F|^2 - 9|y|^4 =", sp.simplify(grad2 - 9*sum(v*v for v in y)**2), "; Laplace F =", sp.simplify(lap))
# (iii) uniformity
Fn = F / np.abs(F).max()
print("chordal cubic on S^4: KS vs uniform p =", stats.kstest(Fn / (1/ (np.sqrt(6)*(4/5)**1.5)) / np.abs(Fn).max() if False else F*np.sqrt(6)/(0.8**1.5), 'uniform', args=(-1, 2)).pvalue,
      "| max |F| normalised =", np.abs(F*np.sqrt(6)/(0.8**1.5)).max())
sn = s_(X); print("Segre cubic on S^4: KS vs uniform on its range p =", stats.kstest(sn, 'uniform', args=(sn.min(), sn.max()-sn.min())).pvalue)
# (iv) beta-ensemble n=3, beta=2 (GUE direction), beta=4 via quaternion skipped
k = 100000; H = rng.standard_normal((k,3,3)) + 1j*rng.standard_normal((k,3,3)); H = H + np.conj(np.transpose(H,(0,2,1)))
ev = np.linalg.eigvalsh(H); ev -= ev.mean(1, keepdims=True); ev /= np.linalg.norm(ev, axis=1, keepdims=True)
t = np.sqrt(6) * (ev**3).sum(1)
print("GUE n=3 eigen-skewness: KS vs Beta(3/2,3/2) on [-1,1] p =", stats.kstest(t, 'beta', args=(1.5, 1.5, -1, 2)).pvalue)
