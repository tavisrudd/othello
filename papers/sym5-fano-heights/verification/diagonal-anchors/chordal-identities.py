"""Exact chart identities over Z[1/10,k,i], k²=k+1, i²=-1."""
from sympy import __version__, I, Matrix, Poly, cancel, discriminant, expand, fraction, rem, symbols

assert __version__ == "1.14.0", "Use SymPy 1.14.0 for the pinned replay"

k, p, v = symbols("k p v")
relation = k*k-k-1

def reduced(expression):
    return expand(rem(expand(expression), relation, k))

def cubic_parts(a,b,x,y,w):
    moving = a**3+a*a*b-2*a*b*b-b**3-b*x*x+(a+b)*y*y+2*x*y*w-a*w*w
    fixed = -a*b*(a+b)+a*x*x+b*y*y-(a+b)*w*w
    return moving, fixed

def cubic(parameter, coordinates):
    moving, fixed = cubic_parts(*coordinates)
    return parameter*moving+fixed

ell = 1+p*p
u = I*(1-p*p)
y0 = 2*I*p
inv_d = (2-k)/2
inv_k = k-1
point = [reduced(value) for value in (
    (-u*u-(k+1)*ell**2)*inv_d, ((k+1)*u*u+k*ell**2)*inv_d,
    u*ell*inv_k, y0*ell*inv_k, -u*y0*inv_k)]
frame = Matrix([[value.coeff(p,j) for j in range(5)] for value in point])
c = symbols('c:5')
cat = c[0]*c[2]*c[4]+2*c[1]*c[2]*c[3]-c[0]*c[3]**2-c[1]**2*c[4]-c[2]**3
scale = 16*(k-2)
assert reduced(frame.det()+32*(5*k-8))==0
assert reduced(cubic(k,frame*Matrix(c))-scale*cat)==0
print("primitive frame determinant = -32(5k-8); primitive cubic = 16(k-2) Cat")

branch = (1-2*k)*(p**12+1)-22*(p**10+p**2)+3*(22*k-11)*(p**8+p**4)+44*p**6
dk_dz = -k**3*(3-k)/20  # z=(1+2/k)^2 at the chordal value
assert reduced(512*dk_dz*cubic_parts(*point)[0]-scale*branch)==0
disc = reduced(discriminant(branch,p))
assert abs(disc)==2**132*5**3, disc
print(f"branch square = B/512; disc(B) = {'-' if disc < 0 else '+'}2^132*5^3; norm of leading coefficient = -5")

# The moving incidence equation must be integral before going down any trait.
# Compute it with k free, not modulo its chordal equation.
d=k*k+k+1
a,b=-(v+k+1)/d,((k+1)*v+k)/d
z=(1+2/k)**2
moving=-(cubic(k,(a,b,0,0,0))+(a-k*b)*v/k**2)
scaled=cancel(moving/(z-5))
num,den=fraction(scaled)
# Multiplication by this denominator clears all poles uniformly on the chart.
assert Poly(cancel(scaled*4*d**3),k,v,domain="ZZ")
incidence=((4-3*k)*v**3+(17-10*k)*v**2+(5-k)*v+3*k-4)/32
assert reduced(32*num-den*32*incidence)==0
error=reduced(discriminant(incidence,v)-(34-21*k)/256)
assert error==0, error
print("4(k²+k+1)^3 clears the moving normalized incidence equation; residue = ((4-3k)v³+(17-10k)v²+(5-k)v+3k-4)/32")
print("disc(residue) = (34-21k)/256; norms of 4-3k, 34-21k are -5, 1")
expected_r_square=16*(k-1)**2*branch/512
v_of_p=-(1-p**2)**2/(1+p**2)**2
assert reduced(cancel((1+p**2)**6*incidence.subs(v,v_of_p)-expected_r_square))==0
for value,norm in [(5*k-8,-1),(k-2,1),(1-2*k,-5),(4-3*k,-5),(34-21*k,1),(k-1,-1),(k+2,5)]:
    assert reduced(value*value.subs(k,1-k))==norm
print("generic endpoint ordinate satisfies the primitive cubic for both marks; multiplier = -4(k-1)/(1+p²)^3 up to the branch sign")

# Good target scaled by x=epsilon² X, y=epsilon³ Y after the integral change at 3.
Z,X=symbols("Z X")
good=X**3+(Z+27)*X**2-72*(Z+27)*X-(Z+27)*(64*Z+2160)
assert expand(16*discriminant(good,X)-2**12*Z**3*(Z+27)**2)==0
print("good target discriminant = 2^12 z^3 (z+27)^2; at z=5 this is a unit at every odd prime other than 5")
x_old=9*(Z-5)*X+3*(Z-5)*(Z+27)
raw=x_old**3-27*(Z-5)**2*(Z+27)*(Z+243)*x_old+54*(Z-5)**3*(Z+27)*(Z**2-486*Z-19683)
assert expand(raw-27**2*(Z-5)**3*good)==0
s=1+2/k
kappa=18*(z+3)/(s-1)
assert cancel(9/kappa-(s-1)/(2*(z+3)))==0
assert reduced(k*(k-1))==1
print("normalized Vélu differential factor = 9/kappa = (s-1)/(2(z+3)); chordal value = 1/(8k), a unit also at 3")
