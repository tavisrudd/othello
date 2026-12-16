import numpy as np
# Monte Carlo of small-window probability, against claimed density including known slope (n=6)
rng=np.random.default_rng(1739)
for n,d,sl in((5,0.60611519636461980,0),(6,0.6891004299373387868,5/12)):
    h=0.02;tot=0;hit=0
    for _ in range(40):
        x=rng.standard_normal((1000000,n));x-=x.mean(1,keepdims=True)
        g=(x**3).mean(1)/((x**2).mean(1))**1.5
        tot+=len(g);hit+=(abs(g)<h).sum()
    p=hit/tot;se=(p*(1-p)/tot)**.5
    exp=2*h*d-sl*h*h
    print(n,'N',tot,'p/(2h)',p/(2*h),'+-',se/(2*h),'expected',exp/(2*h),'z',(p-exp)/se)
