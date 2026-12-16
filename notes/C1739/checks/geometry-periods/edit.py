s=open('dens.py').read()
if "def Gp" not in s:
    s=s.replace("else quad(f,[0,1,2,3,4,5,7])","else Gp(v,n)")
    s=s.replace("def dens(","""def Gp(v,n):
    f=lambda c: c**(n-5)*exp(n*(v*c*c/2-c**6/24))
    if v<1: return quad(f,[0,0.7,1.4,2.2,3,4])
    c0=sqrt(2)*v**0.25; w=1/sqrt(n*v)
    pts=[0]+[c0+j*w for j in range(-12,13,3) if c0+j*w>0]+[c0+16*w]
    return quad(f,pts)
def dens(""",1)
    s=s.replace("s=quad(h,[z[0],-1,0,1,2,4,7,11])","g0=lambda y: h(y**(-mpf(4)/3))*mpf(4)/3*y**(-mpf(7)/3)\n    Y=mpf(4)**-.75; y0=mpf(10)**-3\n    s=quad(h,[z[0],-1,0,1,2,4])+quad(g0,[y0,Y/4,Y/2,Y])+y0*(g0(y0)-(g0(2*y0)-g0(y0))/3*2/3)")
    s=s.replace("mp.dps=25","mp.dps=20")
open('dens.py','w').write(s)
