# Quadratic relation at zero for odd n, constant from critical points, high-precision test.
import sys,pickle
# Run first: odd_n.py n (writes oddN.pkl here). Then: odd_relation.py 5 4000 3/40   or   odd_relation.py 7 6500 3/56,27/3136
import sympy as sp, mpmath as mp
n=int(sys.argv[1]); sp_t=sp.symbols('t'); k=sp.symbols('k'); s=sp.symbols('s',positive=True)
_,w,r,P,A=pickle.load(open('odd%d.pkl'%n,'rb')); t=sp_t
def conc(u):                                   # u = list of u^(j) as expressions in t-free jets handled by product rule
    pass
def concomitant_at(c,jet):                     # sum_i sum_j (-1)^j (A_i u)^(j) u^(i-1-j) at t=c, jet[j]=u^(j)(c)
    tot=0
    for i in range(1,r+1):
        for j in range(i):
            tot+=(-1)**j*sum(sp.binomial(j,l)*sp.diff(A[i],t,j-l).subs(t,c)*jet[l] for l in range(j+1))*jet[i-1-j]
    return sp.simplify(tot)
m=n-2; nu=sp.Rational(m,2)-1
C=0; parts=[]
for q in range(1,(n-1)//2+1):                  # q = size of the positive block; critical height c
    a,b=sp.sqrt(sp.Rational(n-q,q)),sp.sqrt(sp.Rational(q,n-q)); c=sp.sqrt(sp.Rational((n-2*q)**2,q*(n-q)*n)); lam=3*(a+b)/sp.sqrt(n)
    vol=2*sp.pi**sp.Rational(n-1,2)/sp.gamma(sp.Rational(n-1,2))
    K=sp.binomial(n,q)*(2/lam)**sp.Rational(m,2)*sp.pi**sp.Rational(m,2)/(sp.gamma(sp.Rational(m,2))*vol)
    side=-1 if q%2 else 1                      # q odd: one-sided term below c; q even: above c
    lead=lambda l: sp.ff(nu,l)*(side)**l*s**(nu-l)
    # only lowest order in s matters: A_i ~ its leading Taylor term at c
    tot=0
    for i in range(1,r+1):
        Ai=sp.expand(A[i].subs(t,c+side*s))
        for j in range(i):
            g=sp.expand(Ai*s**nu)
            d=sp.diff(g,s,j)*side**j
            tot+=(-1)**j*d*lead(i-1-j)
    val=sp.nsimplify(sp.simplify(sp.limit(sp.expand(tot),s,0)))
    val=sp.nsimplify(sp.simplify(val*K**2*sp.pi**2))
    parts.append(val); C+= val if side==-1 else -val
print('n',n,'pi^2 * critical contributions',parts,' pi^2 C0 =',C)
f=sp.symbols('f0:%d'%(2*r+2)); x=sp.symbols('x1:%d'%(2*w+2),)
jet=[f[j] if j%2==0 else 0 for j in range(r)]
Q0=concomitant_at(0,jet)
sol={}
for j in range(w-1,0,-1):                      # k0 = -1/2-j
    k0=-sp.Rational(1,2)-j; e=0
    for i,p in enumerate(P):
        h=j-i                                  # k0+i = -1/2-h
        if h>=0:
            assert p.subs(k,k0)==0
            e+=sp.diff(p,k).subs(k,k0)*f[2*h]/sp.factorial(2*h)
        else: e+=p.subs(k,k0)*sp.Symbol('m%d'%(-2*h-1))
    sol[j]=e
js=sp.solve(list(sol.values()),[f[2*j] for j in range(1,w)],dict=True)[0]
rel=sp.expand(Q0.subs(js)-C/sp.pi**2); rel=sp.expand(rel*sp.pi**2)
co=sp.Poly(rel/sp.pi**2*1,*sorted(rel.free_symbols,key=str)) 
print('relation:',sp.factor_terms(sp.expand(Q0.subs(js))),'=',C,'/pi^2')
if n<=7:
    J=int(sys.argv[2]); mp.mp.dps=int(J*0.36)+400; Kf=36; st=J//240
    Pm=[[mp.mpf(a.p)/a.q for a in sp.Poly(p,k).all_coeffs()[::-1]] for p in P]
    ev=lambda p,z: sum(a*mp.mpf(z)**e for e,a in enumerate(p))
    from flint import fmpq
    m0=[sp.Integer(1)]
    import subprocess
    M2=mp.mpf((n-2)**2)/((n-1)*n)
    ini={5:['3/40'],7:['3/56',None]}[n]
    ini=[sp.Rational(z) for z in sys.argv[3].split(',')]
    mm=[mp.mpf(1)]+[mp.mpf(z.p)/z.q for z in ini]
    for z in range(J-w+1): mm.append(-sum(ev(Pm[i],z)*mm[z+i] for i in range(w))/ev(Pm[w],z))
    d=[mm[z]/M2**z for z in range(J+1)]; c=[]
    for j in range(J+1): c.append(d[0]); d=[d[i]-d[i+1] for i in range(len(d)-1)]
    idx=[J-st*i for i in range(Kf)]
    def fit(v,pw):
        B=mp.matrix(Kf,Kf);b=mp.matrix(Kf,1)
        for a_,j in enumerate(idx):
            b[a_]=v[j]
            for q in range(Kf): B[a_,q]=mp.mpf(j+1)**(-pw(q))
        return mp.lu_solve(B,b)[0]
    val={'f0':fit(c,lambda q:mp.mpf(1)/2+q)/mp.sqrt(M2*mp.pi)}
    for o in range(1,2*w-2,2):                 # E|T|^o
        h=mp.mpf(o)/2; ww=mp.mpf(1);S=[];a_=mp.mpf(0)
        for j in range(J+1): a_+=ww*c[j];S.append(a_);ww*=(j-h)/(j+1)
        val['m%d'%o]=fit(S,lambda q: mp.mpf(q) if q==0 else h+q-mp.mpf(1)/2)*M2**h
    print({a_:mp.nstr(b,25) for a_,b in val.items()})
    E=sp.expand(Q0.subs(js)); res=mp.mpf(0)
    for mon,cf in sp.Poly(E,*[sp.Symbol(z) for z in val]).terms():
        y=mp.mpf(cf.p)/cf.q
        for z,e in zip(val,mon): y*=val[z]**e
        res+=y
    print('residual',mp.nstr(res*mp.pi**2/mp.mpf(sp.Rational(C).p)*sp.Rational(C).q-1,5))
