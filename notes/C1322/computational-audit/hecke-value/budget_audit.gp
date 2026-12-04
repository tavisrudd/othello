\\ Independent recomputation of the error budget of prop:hecke-value (Table tab:hecke-budget),
\\ Lemma lem:prime-tail, eq:weight-rational, W_c, and the inequalities of cor:delta-zero.
\\ Fresh code, PARI/GP only; exact rationals where the text claims exact values,
\\ otherwise 100-digit floating point (far beyond the printed digits).
\\ Run: gp -q budget_audit.gp < /dev/null
default(realprecision, 100);
q = 2^16 * 7^9 * 11^6;
D = sqrt(q) / (2*Pi)^4;
printf("D = %.12f   D^6 = %.6e   zeta(7)^8 = %.8f\n", D, D^6, zeta(7)^8);

\\ ---- eq:weight-rational: compare with direct Gamma evaluation ----
gc(w, c) = (gamma(c)*gamma(c+1) / (gamma(c+w)*gamma(c+1-w)))^2;
wrat(x, t, c) = ((c-1)!*c!)^2 * t^2 * prod(k = 1, x-1, (k^2+t^2)^2) / (prod(k = x, x+c-1, k^2+t^2) * prod(j = 1, c, (j-x)^2+t^2));
maxrel = 0.;
{
  foreach([10, 11, 7, 8], c, for (x = 1, 7, if (x > c, next);
    foreach([0.3, 1.7, 4.2, 13.5, 31.0], t,
      my(a = abs(gamma(x+I*t)^4 * gc(x+I*t, c)), b = wrat(x, t, c));
      maxrel = max(maxrel, abs(a/b - 1)))));
}
printf("eq:weight-rational vs direct Gamma: max relative deviation %.3e over c in {7,8,10,11}, 1<=x<=min(c,7), 5 heights\n", maxrel);

\\ ---- W_c exactly: residues of the uncancelled rational function at x = 7 ----
Wexact(c) = {
  my(N = ((c-1)!*c!)^2 * t^2 * prod(k = 1, 6, (k^2+t^2)^2),
     Dn = prod(k = 7, 7+c-1, k^2+t^2) * prod(j = 1, c, (j-7)^2+t^2),
     R = N/Dn, num = numerator(R), den = denominator(R), dd = deriv(den, t), s = 0);
  \\ poles of the reduced function at t = i k, k = 1..c+6; all simple after reduction
  for (k = 1, c+6, my(z = k*I);
    if (subst(den, t, z) == 0, if (subst(dd, t, z) == 0, error("double pole"));
      s += subst(num, t, z) / subst(dd, t, z)));
  \\ (1/2pi) * 2 pi i * sum of residues in the upper half plane
  I * s;
}
W10 = Wexact(10); W11 = Wexact(11);
print("W_10 = ", W10, "   archive 7848090412646400/86822723: ", W10 == 7848090412646400/86822723);
print("W_11 = ", W11, "   archive 45524312064000/392863: ", W11 == 45524312064000/392863);
\\ numerical cross-check by quadrature of the Gamma expression
Wnum(c) = 2*intnum(t = 0, [oo, 1], exp(real(4*lngamma(7+I*t) + 2*(lngamma(c)+lngamma(c+1) - lngamma(c+7+I*t) - lngamma(c-6-I*t))))) / (2*Pi);
printf("numerical quadrature: W_10 %.15e (exact %.15e), W_11 %.15e (exact %.15e)\n", Wnum(10), W10*1., Wnum(11), W11*1.);

\\ ---- Lemma prime-tail ----
X = 4*10^8; s = 7;
SX = (s/((s-1)*(log(X)-1.1)) - 1/(log(X)-1)) * X^(1-s);
printf("S_X bound = %.8e  (< 2.2446e-54: %d);  coefficient of X^-6 = %.8f\n", SX, SX < 2.2446e-54, SX*X^6);
printf("ratio of the all-integer bound X^-6/6 to the prime bound: %.3f\n", (X^-6/6)/SX);
piX = primepi(X);
printf("pi(4e8) = %d;  Dusart lower %.1f, upper %.1f\n", piX, X/(log(X)-1), X/(log(X)-1.1));

\\ ---- (i) Euler product tail ----
Ei(Wc) = 8*zeta(7)^8*(1/6+1/7)*D^6*Wc*SX;
printf("(i): c=10 %.6e (table <= 3.853e-9), c=11 %.6e (table <= 4.939e-9)\n", Ei(W10), Ei(W11));
\\ the archive uses S_X with the printed upper bound 2.2446e-54 rounded? it uses the ball of the formula
\\ ---- (ii) strip integrals: printed formula and exact comparison ----
Ix(x, c) = concat(vector(c, i, x+i-1), if (c-x >= x, vector(c-2*x+1, i, x+i-1), []));
Jbound(x, c) = D^(x-1)*zeta(x)^8*(1/(x-1)+1/x) * ((c-1)!*c!)^2 * x / (2*prod(i = 1, #Ix(x,c), Ix(x,c)[i]^2));
\\ exact (1/2pi) integral of the weight on Re w = x, by residues of the uncancelled form
Wline(x, c) = {
  my(N = ((c-1)!*c!)^2 * t^2 * prod(k = 1, x-1, (k^2+t^2)^2),
     Dn = prod(k = x, x+c-1, k^2+t^2) * prod(j = 1, c, (j-x)^2+t^2), R = N/Dn, s = 0);
  for (k = 1, x+c, my(ser = subst(R, t, k*I + e) + O(e^4)); s += polcoef(ser, -1, e));
  I*s;
}
{
  foreach([[10, 12], [11, 13]], ch, my(c = ch[1], hden = ch[2], J2, J4, mesh, tail);
    J2 = Jbound(2, c); J4 = Jbound(4, c);
    printf("c=%d: #I_2=%d #I_4=%d (2c+1-2x: %d %d)\n", c, #Ix(2,c), #Ix(4,c), 2*c-3, 2*c-7);
    printf("  J2 bound %.6e, J4 bound %.6e\n", J2, J4);
    printf("  exact weight integral vs bound: x=2 %.6e <= %.6e ; x=4 %.6e <= %.6e\n",
           Wline(2,c)*1., ((c-1)!*c!)^2*2/(2*prod(i=1,#Ix(2,c),Ix(2,c)[i]^2))*1.,
           Wline(4,c)*1., ((c-1)!*c!)^2*4/(2*prod(i=1,#Ix(4,c),Ix(4,c)[i]^2))*1.);
    mesh = (J2+J4)/(exp(2*Pi*hden)-1);
    tail = 2*D^2*((c-1)!*c!)^2*zeta(3)^8/(Pi*(4*c-10)*50^(4*c-10));
    printf("  discretization %.6e, node tail %.6e\n", mesh, tail);
    \\ check the |t|^-(4c-10) weight bound on Re w = 3 at a few heights
    my(worst = 0.); foreach([1.0, 2.5, 10.0, 50.0, 200.0], tt,
      worst = max(worst, wrat(3, tt, c) / (((c-1)!*c!)^2 * tt^-(4*c-10))));
    printf("  max over heights of weight(3+it)/(((c-1)!c!)^2 |t|^-(4c-10)) = %.4f (must be <= 1)\n", worst));
}

\\ ---- (iii) Taylor/binning and omitted prime powers ----
first = prod(j = 0, 20, (51+j)/(j+1)/128);
taylorb = 8*(129/128)^3*log(zeta(3))*first/(1 - (51+21)/(128*22));
b = 3/4;
omitted = 8*2^(44*(b-3))*zeta(2*b)/(1-2^(-b));
printf("(iii) Taylor %.6e (table 4.75e-27), omitted prime powers %.6e (table 8.2e-29)\n", taylorb, omitted);
printf("max |w| on grid = |3+50i| = %.6f < 51\n", abs(3+50*I));
\\ sanity: a sharper geometric ratio bound check: (|w|+j)/((j+1)128) <= (51+j)/((j+1)128) decreasing in j
\\ direct check of the Taylor remainder on one worst-case instance
{
  my(w = 3+50*I, d = 1/128., rem = 0., bnd = 0.);
  rem = abs((1+d)^(-w) - sum(j = 0, 20, binomial(-w, j)*d^j));
  printf("worst-case instance: |(1+1/128)^-w - Taylor_20| = %.3e  vs first*ratio-series %.3e\n",
         rem, first/(1 - (51+21)/(128*22)));
}

\\ ---- cor:delta-zero ----
lo = 0.859331516026; hi = 0.859331530319; H0lo = 0.859331514;
a1 = 0.859331516026/0.859331523172515 - 1;
a2 = 0.859331530319/0.859331523172514 - 1;
printf("cor:delta-zero: lower %.6e, upper %.6e (claim |.|<8.3164e-9: %d %d)\n", a1, a2, a1 > -8.3164e-9, a2 < 8.3164e-9);
printf("1/22776299 = %.6e  (> 4.3e-8: %d);  margin ratio %.2f\n", 1/22776299., 1/22776299. > 4.3e-8, (1/22776299.)/8.3164e-9);
\\ also with the c=11 enclosure
printf("c=11 enclosure: %.6e  %.6e\n", 0.859331514015/0.859331523172515 - 1, 0.859331532330/0.859331523172514 - 1);
\\ the radius of the squared enclosure from the disk
{
  foreach([[10, 3853, 1184, 1], [11, 4939, 3, 1]], v,
    my(err = v[2]*1e-12 + v[3]*1e-15 + v[4]*1e-15, mid = 0.8593315231725, m = sqrt(mid));
    printf("c=%d: error radius %.6e; (|L|-e)^2 = %.12f, (|L|+e)^2 = %.12f\n", v[1], err, (m-err)^2, (m+err)^2));
}
