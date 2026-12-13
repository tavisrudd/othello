"""Final, prespecified test. No tuning on the last 16 words."""
import json
import numpy as np
from scipy.optimize import minimize_scalar
from screen import features, ridge
from adapt import evaluate, Y, I

labels=Y-1/8
grid=(.001,.01,.1,1.,10.)


def centered(x):
    a=x-x[:16].mean(0)
    return a/np.sqrt(np.sum(a[:16]**2)/16)


def loss(a):
    return float(np.sum((a@labels-labels)**2)/16)


def score(a):
    return [dict(mse=round(loss(part),8),
                 right=int(np.sum((part@labels).argmax(1)==labels.argmax(1))))
            for part in np.split(a,2)]


def normalized(x,i):
    base= centered(x[i])
    dictionary=centered(x[i-1])
    teacher=ridge(centered(x[11]))
    lam=min(grid,key=lambda l:loss(ridge(base,l)[:16]))
    a=ridge(base,lam)
    whole=ridge(np.hstack((base,dictionary)),lam)
    out=dict(base=score(a),full=score(whole),teacher=score(teacher),penalty=lam)
    basis=np.linalg.qr(dictionary[:32].T,mode='reduced')[0]
    u=dictionary@basis
    r=np.linalg.solve(base[:16]@base[:16].T+lam*I,u[:16]).T
    g=r@u[:16]
    h=np.linalg.cholesky(np.linalg.inv(np.eye(len(g))+g))
    p=(u[16:]-a@u[:16])@h
    q=h.T@r
    swap=np.roll(np.arange(16),8)
    for arm,target in [('joint',teacher[:16]),('task',None),('swap',teacher[:16][swap][:,swap])]:
        terms=[(labels,labels-a[:16]@labels)]
        if target is not None:
            terms.append((I,target-a[:16]))
        def improvement(w,err):
            L=p[:16].T@err@(q@w).T
            return (L+L.T)/32
        L1,L2=improvement(*terms[0]),improvement(*terms[-1])
        def eig(t):
            return np.linalg.eigh(t*L1+(1-t)*L2)
        def objective(t):
            return eig(t)[0][-1]
        sol=minimize_scalar(objective,bounds=(0,1),method='bounded',options={'xatol':1e-13})
        t=min((0.,sol.x,1.),key=objective)
        top,v=eig(t)
        z=v[:,-1]
        slope=min(z@L@z for L in (L1,L2))
        assert slope>0 and top[-1]-slope<1e-7
        delta=np.outer(p@z,z@q)
        steps=[np.sum((delta[:16]@w)*err)/np.sum((delta[:16]@w)**2) for w,err in terms]
        step=min(1.,*steps)
        hz=h@z
        weights=basis@hz*np.sqrt(step/(1-step*hz@g@hz))
        assert np.linalg.norm(weights)<1+1e-9
        fitted=ridge(np.column_stack([base,dictionary@weights]),lam)
        np.testing.assert_allclose(fitted,a+step*delta,atol=1e-9)
        for w,err in terms:
            assert np.linalg.norm(err-(fitted[:16]-a[:16])@w)<np.linalg.norm(err)
        out[arm]=score(fitted)
    return out


def experiment(x):
    outputs={}
    for mode,fn in [('normalized',normalized),('original',evaluate)]:
        rows={str(i+1):fn(x,i) for i in (3,5,7,9)}
        def select(arms):
            _,depth,arm=min((row[k][0]['mse'],d,k) for d,row in rows.items() for k in arms)
            return [depth,arm,rows[depth][arm][1]]
        controls=['base','task','full']
        if mode=='original':
            controls.append('tuned')
        outputs[mode]=dict(rows=rows,student=select(controls),joint=select(['joint']),swap=select(['swap']))
    return outputs


if __name__=='__main__':
    x=features([0,1,2,3,6,7])
    order=np.r_[16:32,0:16,32:48]
    print(json.dumps(dict(original=experiment(x),reverse=experiment(x[:,order])),indent=1,sort_keys=True))
