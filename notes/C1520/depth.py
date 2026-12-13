import json
import numpy as np
from adapt import evaluate
from screen import features, ridge

def gram(z):
    v=z[:32]-z[:32].mean(axis=0)
    m=v@v.T
    return m/np.linalg.norm(m)

def diagnostic(x):
    result={}
    for i in (3,5,7,9):
        row=evaluate(x,i)
        row['cka']=round(float(np.sum(gram(x[i])*gram(x[-1]))),8)
        row['distance']=round(float(np.linalg.norm(ridge(x[i])[:16]-ridge(x[-1])[:16])),8)
        row['spread']=round(float(np.linalg.norm(x[i,:32]-x[i,:32].mean(axis=0))**2/32),8)
        result[str(i+1)]=row
    return result

if __name__=='__main__':
    print(json.dumps(diagnostic(features(range(6))),indent=1,sort_keys=True))
