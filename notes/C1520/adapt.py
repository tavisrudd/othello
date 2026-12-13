"""Fixed, one-direction ridge adaptation. All selection uses the first 32 rows."""
import json
import numpy as np
from screen import features, ridge, metric

Y = np.tile(np.eye(8), (2,1))
I = np.eye(16)


def evaluate(x, s=3, t=11):
    base = x[s]
    raw = x[s-1]
    # Preserve all training and calibration directions and their inner products.
    orth = np.linalg.qr(raw[:32].T, mode='reduced')[0]
    u = raw@orth
    a = ridge(base)
    teacher = ridge(x[t])
    b = np.linalg.inv(base[:16]@base[:16].T+.1*I)
    r = u[:16].T@b
    g = r@u[:16]
    d,v = np.linalg.eigh((g+g.T)/2)
    h = (v / np.sqrt(1+d))@v.T
    left = (u[16:]-a@u[:16])@h
    right = h@r
    swap = np.roll(np.arange(16),8)
    penalty = min((.001,.01,.1,1.,10.), key=lambda lam: metric(ridge(base,lam)[:16])['mse'])
    def score(mat):
        return [metric(mat[:16]),metric(mat[16:])]
    out = {name:score(mat) for name,mat in (
        ('base',a),('teacher',teacher),('tuned',ridge(base,penalty)),
        ('full',ridge(np.hstack([base,raw]))))}
    out['penalty'] = penalty
    for name,target in [('task',None),('joint',teacher[:16]),
                        ('swap',teacher[:16][swap][:,swap])]:
        # Average the squared Euclidean loss over calibration rows.
        pairs = [(Y, Y-a[:16]@Y)]
        if target is not None:
            pairs.append((I, target-a[:16]))
        def grad(w,err):
            z = left[:16].T@err@(right@w).T
            return (z+z.T)/32
        l0 = grad(*pairs[0])
        l1 = grad(*pairs[-1])
        lo,hi=0.,1.
        for _ in range(60):
            alpha = (lo+hi)/2
            eig,vecs = np.linalg.eigh(alpha*l0+(1-alpha)*l1)
            vec = vecs[:,-1]
            if vec@(l0-l1)@vec < 0:
                lo=alpha
            else:
                hi=alpha
        change = np.outer(left@vec,vec@right)
        gains = []
        for w,err in pairs:
            slope = change[:16]@w
            gains.append(np.sum(slope*err)/np.sum(slope**2))
        assert min(gains)>0
        assert min(vec@l@vec for l in (l0,l1)) >= eig[-1]-1e-9
        step=min(1.,*gains)
        a1 = a+step*change
        direction=h@vec
        coeff=direction*np.sqrt(step/(1-step*direction@g@direction))
        assert np.linalg.norm(coeff)<=1+1e-10
        refit=ridge(np.column_stack([base,raw@(orth@coeff)]))
        np.testing.assert_allclose(refit,a1,atol=1e-10)
        for w,err in pairs:
            assert np.linalg.norm(err-step*change[:16]@w)<np.linalg.norm(err)
        out[name]=score(a1)
    return out


if __name__=='__main__':
    print(json.dumps(evaluate(features(range(6))),sort_keys=True,indent=1))
