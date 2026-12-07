\\ C1392 ysearch.gp: bounded search for rational points on the sheet curve Y : z^2 = P8(h)
\\ (genus 3, hyperelliptic; the curve X_K through which row 7 of the avoider table factors).
\\ P8 is recomputed from the definition of D(h) in
\\ sheets.gp of the verification package of the source paper (Lemma 6.2) and compared with its printed value.
\\ Searched domain: h = a/b with |a|, |b| <= B (hyperellratpoints), plus the two points at infinity.
\\ Run (from this directory): gp -q -D parisizemax=2G ysearch.gp
B = 10^6;
q = h^2+9*h+27; xh = h^3/q; yh = h*q;
J1(t) = (t+27)*(t+243)^3/t^3;
J3(t) = (t+27)*(t+3)^3/t;
dl(t) = -2*(t-5)*(t^2-486*t-19683)/(t+243);
J15 = 2^14*31^3/5^3;
JJ = J1(yh);
D = 5*JJ*(JJ-J15)*dl(yh)*dl(729/xh);
sqf(F) = { my(n = numerator(F)*denominator(F), f = factor(n), r = 1);
  for(i = 1, matsize(f)[1], if(poldegree(f[i,1]) > 0 && f[i,2] % 2, r *= f[i,1])); r };
P8 = sqf(D); P8 = P8 / content(P8); if(pollead(P8) < 0, P8 = -P8);
if(!issquare(D / P8), error("D / P8 not a square"));
if(P8 != 25*h^8 + 4320*h^7 + 671436*h^6 + 6135264*h^5 + 36221094*h^4 + 165652128*h^3 + 489476844*h^2 + 85030560*h + 13286025, error("P8 differs from sheets.txt"));
print("ok P8 recomputed and equal to the value printed by sheets.gp; leading coefficient 25 = 5^2, so Y has two rational points at infinity (cusps, j = oo)");
CM = [0, 54000, -12288000, 1728, 287496, -3375, 16581375, 8000, -32768, -884736, -884736000, -147197952000, -262537412640768000];
pts = hyperellratpoints(P8, B);
print("search bound B = ", B, ": affine rational points found: ", #pts);
{for(i = 1, #pts, my(h0 = pts[i][1], z0 = pts[i][2], y0 = subst(yh, h, h0), jj);
  if(y0 == 0, print("  h = ", h0, ", z = ", z0, ", cusp (y = 0, j = oo)"),
    jj = J3(y0); print("  h = ", h0, ", z = ", z0, ", j = ", jj, ", CM: ", setsearch(Set(CM), jj) > 0)))}
print("done");
quit;
