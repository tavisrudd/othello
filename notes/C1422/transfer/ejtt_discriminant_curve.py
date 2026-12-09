from sympy import symbols, Rational, solve, factor, nsimplify, Poly, S
t,z=symbols('t z')
a,c,e=15,-22,-9   # y^2 = (5t^2-9)(3t^2+1) = 15t^4 -22t^2 -9
I=12*a*e+c**2; J=72*a*c*e-2*c**3
j=Rational(6912)*I**3/(4*I**3-J**2)
print("j(y^2=(5t^2-9)(3t^2+1)) =", j, "== 71^3/2160 ?", j==Rational(71**3,2160))
jr=(z+27)*(z+3)**3/z; jq=(z+27)*(z+243)**3/z**3
for name,f in [("root",jr),("quot",jq)]:
    num=Poly(factor((f-j).together().as_numer_denom()[0]),z)
    print(name, "factorization over Q:", factor(num.as_expr()))
