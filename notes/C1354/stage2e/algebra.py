"""Characteristic-zero gauge, two quotient maps, and integral model identities."""
import json
from math import comb
import sympy as S

a,s,t,c,x,y,z,u,v,b,h,k,o = S.symbols("a s t c x y z u v b h k o")
def zero(f):
    assert S.cancel(f) == 0, S.factor(f)

def red(f):
    return S.rem(S.expand(f),o**2+o+1,o).expand()

e2,e3 = x*y+y*z+z*x, x*y*z
G = (x*y)**2+(y*z)**2+(z*x)**2
quartic = x**4+y**4+z**4+a*G
zero(quartic-((x+y+z)**4-4*(x+y+z)**2*e2+(a+2)*e2**2-2*(a-2)*(x+y+z)*e3))

# The good-frame connection, through order s^2 in W0, gives the two slots below.
w02 = S.Matrix([-S.Rational(1,4),S.Rational(1,16)])
w00 = S.Matrix([1,0])
alpha = 72*w00
beta = 90*w00+(216-72)*w02
assert list(beta)==[54,9]
# W1 has middle binomial denominator 3. Its pairing with W2 is -det^3/3.
e,f,g,j = S.symbols("e f g j")
def symmetric(rows):
    p = S.Poly(S.prod(E+F*x for E,F in rows),x)
    return [p.nth(i)/comb(3,i) for i in range(4)]
U,V = (e,f),(g,j)
w1,w2 = symmetric([U,U,V]),symmetric([U,V,V])
zero(sum((-1)**i*comb(3,i)*w1[i]*w2[3-i] for i in range(4))+(e*j-f*g)**3/3)
C=1/(4*S.pi**2)
connection=s/(2*(s**2+3)*(s**2+4))
cup=S.factor(-(8*S.pi*S.I)**3/3*(9*C/s)**2*2*connection)
zero(cup-864*S.I/(S.pi*s*(s**2+3)*(s**2+4)))
coeff=S.factor((-2*S.pi*cup/S.I/(2*s)).subs(s**2,a-2))
zero(coeff-(288/(a+1)-216/(a+2)-72/(a-2)))

# Signed 2-isogeny and the model reached after applying it twice.
Y2=x**3+u*x**2+v*x
X1=Y2/x**2
zero(Y2*((v-x**2)/x**2)**2-(X1**3-2*u*X1**2+(u**2-4*v)*X1))
zero(S.diff(X1,x)+(v-x**2)/x**2)
gamma,eps=2*a*(a-2),a*a-4
X1=x+gamma-2*eps
zero(X1*(X1-gamma+2*eps)*(X1-gamma-2*eps)
     -(x**3+(gamma-6*eps)*x**2-4*eps*(gamma-2*eps)*x))
zero((gamma-6*eps)**2+16*eps*(gamma-2*eps)-(gamma+2*eps)**2)
at=(2*t*t+5)/(t*t-1)
ap=-3-a
zero(((-2*(gamma-6*eps))*(-t/2)**2-2*ap*(ap-2)).subs(a,at))
zero(((gamma+2*eps)**2*(-t/2)**4-(ap**2-4)**2).subs(a,at))

# Quartics in the two integral disks, including the residue in the Fourier chart.
A=x*x+x*y+y*y
B=x*y*(x+y)
Qa=S.expand(quartic.subs({a:-2+16*b,z:2*u-x-y})/16)
def mod2(f):
    return S.Poly(S.expand(f),u,v,x,y,z,b,modulus=2)
assert mod2(Qa-(u**4+A*u**2+B*u+b*A**2)).is_zero
old=[z+2*u+2*v,z+2*o**2*u+2*o*v,z+2*o*u+2*o**2*v]
# Old coordinates here are multiplied by 3; the Fourier matrix unit makes no difference.
Fb=red(quartic.subs(a,-1-16*b).subs(dict(zip((x,y,z),old)), simultaneous=True)/16)
assert mod2(Fb-((u**2+z*v)*(v**2+z*u)+b*z**4)).is_zero
yminus,zold=red((old[1]-old[2])/2),old[2]
yplus=red((old[1]+old[2])/2)
zero(red(yminus*yplus-(old[1]**2-zold**2)/4))

def delta(a1,a2,a3,a4,a6):
    b2,b4,b6=a1*a1+4*a2,a1*a3+2*a4,a3*a3+4*a6
    b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    return -b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6

Delta=-256*(a-2)**6*(a+1)*(a+2)**4
ab=-1-16*b
r,gm=ab**2-4,2*ab*(ab-2)
coefB=[1,(3*r+gm-1)/4,0,r*(2*r+gm)/8,r**2*(2*r+gm)/64]
assert all(S.Poly(q,b).domain == S.ZZ for q in list(map(S.expand,coefB)))
zero(delta(*coefB)-Delta.subs(a,ab)/2**12)
assert S.Poly(S.expand(delta(*coefB)-b),b,modulus=2).is_zero
aa=-2+16*b
coefA=[1,b*(8*b-3),0,b**2*(4*b-1)**2,0]
zero(delta(*coefA)-Delta.subs(a,aa)/2**36)
assert S.Poly(S.expand(delta(*coefA)-b**4),b,modulus=2).is_zero
w=2*(1+2*h)
zero(((at+2)/16).subs(t,1/w)-(1+3*h+3*h**2)/(1-w*w))
T=S.Rational(5,2)
assert S.cancel(at.subs(t,T))==S.Rational(10,3) and S.Rational(-2)/T==S.Rational(-4,5)
# At the ternary anchor Q=0 implies G=-(x^2-y^2)^2 mod 3.
assert S.Poly(S.rem(G+(x*x-y*y)**2,z*z+x*x+y*y,z),x,y,modulus=3).is_zero
def log_coeff(q):
    return S.factorint(abs(q.p)),S.factorint(q.q)
targets = [S.Rational(10,3),S.Rational(-19,3)]
result=[]
for tar in targets:
    coeffs={}
    for fac,rat in [(-288,(tar+1)/3),(192,(tar+2)/4)]:
        n,d=log_coeff(rat)
        for prime in set(n)|set(d):
            coeffs[int(prime)]=coeffs.get(int(prime),0)+int(fac*(n.get(prime,0)-d.get(prime,0)))
    result.append(coeffs)
print(json.dumps({"gauge_over_C":[list(map(int,alpha)),list(map(int,beta))],
    "analytic_residues":{"-1":288,"-2":-216,"2":-72},
    "dual_differential":str(-2/T), "horizontal_log_coefficients_A_B":result,
    "dyadic_good_discriminants_mod_2":["b^4","b"],"dyadic_quartics_mod_2":[str(mod2(Qa).as_expr()),str(mod2(Fb).as_expr())],
    "ternary_anchor":"two conics meeting at four sign points"},indent=2,sort_keys=True))
