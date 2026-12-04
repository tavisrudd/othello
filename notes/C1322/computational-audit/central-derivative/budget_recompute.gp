\\ Fresh recomputation of the closed-form error budget of thm:analytic-order (tab:central-budget)
\\ and an independent numerical cross-check of L(3), L''(3) through PARI's own lfun machinery.
\p 60
default(parisizemax, 6*10^9);
N5 = 2^12*11^5; print("N5 = ", N5, "  (claimed 659664896) ", N5==659664896);
Q = sqrt(N5)/(2*Pi)^3;
B(c,k,th) = Q^c*gamma(c+1)*gamma(c+2)*gamma(c+3)/(c^k*cos(th)^(3*c+6));
D(c,k) = B(c,k,Pi/6)*(1+1/(c-1/2))^6;
m = 320000; h = 1/7; th = Pi/6;
{
for(i=1,2, my(k=[1,3][i]);
  my(e1 = 2*B(14,k,Pi/20)*m^(1-14)*3^6/(3*Pi*(Pi/20)));
  my(e2 = 2*(D(1,k)+D(3,k))/(3*Pi*th*(exp(2*Pi/h)-1)));
  my(e3 = 2*h*D(2,k)*exp(-3*th*h*211)/(Pi*(1-exp(-3*th*h))));
  printf("k=%d: (1) tail %.6e  (2) discretization %.6e  (3) grid %.6e  | ceil-millionths [%d,%d,%d]\n",
         k, e1, e2, e3, ceil(e1*10^6), ceil(e2*10^6), ceil(e3*10^6)));
}
\\ zeta(3/2) <= 3 and zeta(c+1/2) <= 1+1/(c-1/2) at c=1,2,3
print("zeta(3/2)=", zeta(3/2)*1., "  zeta bounds ok: ", vector(3,c, zeta(c+1/2) <= 1+1/(c-1/2)));
beta = log(Q) + 5/2 - 3*Euler; betap = Pi^2/2 - 9/4;
print("check beta via psi: ", abs(beta - (log(Q)+psi(1)+psi(2)+psi(3))) < 1e-50, "  beta' via psi': ", abs(betap - (psi(1,1)+psi(2,1)+psi(3,1))) < 1e-50);
printf("Q=%.9f beta=%.9f beta^2-beta'=%.9f\n", Q, beta, beta^2-betap);
c2 = beta^2 - betap;
\\ interval from the rounded table entries: [z^2]Phi in [40.146790,40.146793], |Phi(0)|<1.6e-5 => |L(3)|<8e-6
lo = 40.146790 - c2*8e-6; hi = 40.146793 + c2*8e-6;
printf("L''(3) from rounded table: (%.7f, %.7f)  claimed (40.146577, 40.147006)\n", lo, hi);
\\ Independent numerical cross-check (non-rigorous, PARI lfun with its own smoothing/theta method)
E = ellinit([0,-1,0,-77,289]); print("conductor E = ", ellglobalred(E)[1]);
L = lfunsympow(E, 5); print("lfunsympow data: k=", L[4], " N=", L[5], " eps=", L[6], "  Vga=", L[3]);
a = lfunan(L, 121); print("a_2=", a[2], " a_4=", a[4], " a_11=", a[11], " a_121=", a[121]);
\p 30
print("L(3)   = ", lfun(L, 3));
print("L''(3) = ", lfun(L, 3, 2));
