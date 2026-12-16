exec(open('priv.py').read().split("def known")[0])
src=open('priv.py').read(); exec(src[src.index("F=lambda"):src.index("lam=1.")]); exec(src[src.index("def BC"):src.index("for C in (1,1.5")])
def ball(C,lam):
    z=(np.arange(40000)+.5)*10/40000; best=0
    for R in np.arange(.5,4,.005):
        h=1/(2*R+1/lam); s=math.sqrt(C); g=h*(norm.cdf((z+R)*s)-norm.cdf((z-R)*s)); best=max(best,2*np.minimum(g,norm.pdf(z)).sum()*10/40000)
    return best
for C,l in ((1,1.),(2,1.),(4,1.),(4,3.),(10,3.)): print(C,l,'all',BC(C,l,S=10,m=1500)[0],'ball',ball(C,l),'known',Binf(l))
