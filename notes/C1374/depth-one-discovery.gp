\\ Discovery of K_1 = Q(2^(1/3)), a root t_1 and the square class of Delta_1 (PARI/GP).
\\ Native Ergodis has no number-field arithmetic. The exact identities found here are
\\ certified without PARI by papers/sym5-griffiths-tower/verification/arithmetic/transport.py.
\\ Run: nix shell nixpkgs#pari --command gp -q notes/C1374/depth-one-discovery.gp < /dev/null
P = x^3 + 200786283/1331*x^2 - 176969853/121*x + 387420489/11;  \\ g_w
print("polredabs: ", polredabs(P));
K = bnfinit(y^3 - 2, 1); m = y^3 - 2;
t1 = lift(nfroots(K, P)[1]); print("t1 = ", t1);
a(t) = (t-5)*(t+3)*(t^2+18*t-27);
b(t) = (t-5)*(t+243)*(t^2-486*t-19683);
D = lift(Mod(a(-729/11)*b(t1), m));
h = lift(Mod((y-1)*(1+2*y)*(3+y)*(y^2-y-3)*(2*y^2-11*y-47), m)); print("h = ", h);
print("sqrt(D/h) = ", nfroots(K, x^2 - lift(Mod(D/h, m)))[1]);
print("N(h) = ", factor(norm(Mod(h, m))));
