\\ Independent controls for the two elliptic point-order factorisation failures.
E = ellinit([0, 0, 0, -3024, -26136]);
q = 1662803;
if(!isprime(q), error("residual factor must be prime"));
if(Mod(q, q)^(q-1) != 0, error("original Fermat-base collision missing"));
p = 94775777;
if(!isprime(p) || ellap(E, p) != 3993 || p + 1 + 3993 != 3*19*q, error("first control disagrees"));
p = 793193719;
if(!isprime(p) || ellap(E, p) != 36689 || p + 1 - 36689 != 3^2*53*q, error("second control disagrees"));
if(primepi(793350000-1) - primepi(793050000-1) != 14544, error("window prime count disagrees"));
print("PASS: prime residual, two traces, both point-order factorizations, and 14544 window primes");
