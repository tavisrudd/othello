\\ C1377: the sibling sign as a function on the curve of forward steps x -> y.
\\ x = h^3/q, y = h q, q = h^2+9h+27: J_3(x) = J_1(y), y != 729/x (Hauptmodul of X_0(9)).
\\ D = 5 J (J - J_1(5)) delta(y) delta(729/x), J = J_1(y): varsigma = (D/p) at the step x -> y.
\\ Prints the squarefree parts of D and of x D with degrees, and the genus of z^2 = (that).
q = h^2+9*h+27; x = h^3/q; y = h*q;
J1(t) = (t+27)*(t+243)^3/t^3;
J3(t) = (t+27)*(t+3)^3/t;
dl(t) = -2*(t-5)*(t^2-486*t-19683)/(t+243);
if(J3(x) != J1(y), error("parametrization"));
if(y == 729/x, error("backtracking"));
if(x*y != h^4, error("square class"));
JJ = J1(y);
J15 = 2^14*31^3/5^3;
D = 5*JJ*(JJ-J15)*dl(y)*dl(729/x);
core1(F) = { my(n = numerator(F)*denominator(F), f = factor(n), c = content(n), r = 1);
  for(i = 1, matsize(f)[1], if(type(f[i,1]) == "t_POL" && poldegree(f[i,1]) > 0 && f[i,2] % 2, r *= f[i,1]));
  [core(numerator(c)*denominator(c)) * sign(pollead(n)) , r] };
show(name, F) = { my(c = core1(F), d = poldegree(c[2]));
  print(name, ": constant ", c[1], " ; squarefree part ", c[2]);
  print(name, ": degree ", d, " ; branch points ", d + (d % 2), " ; genus ", max(0, (d + (d % 2))/2 - 1)); };
show("D", D);
show("x*D", x*D);
show("x", x);
show("J-1728", JJ-1728);
show("J", JJ);
show("J-J_1(5)", JJ-J15);
show("delta(y)*delta(729/x)", dl(y)*dl(729/x));
