\\ row2.gp: the j-maps used for row 2 of the avoider table.
\\ (1) The j-map of the RSZB group 9.27.0.1 recorded in rszb-data/gl2_3adic.txt equals
\\     f(x) = 3^7 (x^2-1)^3 (x^6+3x^5+6x^4+x^3-3x^2+12x+16)^3 (2x^3+3x^2-3x-5) / (x^3-3x-1)^9,
\\     the function of Elkies, arXiv:math/0612734, Section 2 (values checked against its table:
\\     f(1/0) = 4374, f(0) = -44789760, f(-2) = 419904).
\\ (2) The j-map of 3.3.0.1 recorded there is t^3.
\\ (3) 2x^3+3x^2-3x-5 = 3(x+1)^3 - (x+2)^3, and f / (3 (2x^3+3x^2-3x-5)) is the cube of a rational function.
\\ Run from this directory:  gp -q row2.gp
L = readstr("rszb-data/gl2_3adic.txt");
{ for(i = 1, #L, my(v = strsplit(L[i], ":"));
    if(v[1] == "9.27.0.1", jm = eval(v[28]));
    if(v[1] == "3.3.0.1", j3 = eval(v[28]))); }
f = 3^7*(x^2-1)^3*(x^6+3*x^5+6*x^4+x^3-3*x^2+12*x+16)^3*(2*x^3+3*x^2-3*x-5)/(x^3-3*x-1)^9;
{print("(1) j-map of 9.27.0.1 equals Elkies' f: ", subst(jm, t, x) == f,
      "; f(1/0) = ", pollead(numerator(f)) / pollead(denominator(f)), ", f(0) = ", subst(f, x, 0), ", f(-2) = ", subst(f, x, -2));}
print("(2) j-map of 3.3.0.1: ", j3);
c = f / (3*(2*x^3+3*x^2-3*x-5));
{print("(3) identity: ", 2*x^3+3*x^2-3*x-5 == 3*(x+1)^3 - (x+2)^3,
      "; f / (3(2x^3+3x^2-3x-5)) is a cube in Q(x): ", ispower(numerator(c), 3) && ispower(denominator(c), 3));}
print("done");
quit;
