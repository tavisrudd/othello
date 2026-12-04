\\ Reproduce the bound used by PARI 2.17.3 bnfcertify at degree > 20.
default(realprecision,60);
D=5^25*37^16; n=24; r2=10;
B=ceil(n!/n^n*(4/Pi)^r2*sqrt(D));
print("Minkowski-prime-bound=",B);
print("prime-count-asymptotic-only=",floor(B/log(B)));
print("at-one-million-primes-per-second-days=",B/log(B)/10^6/86400);
quit
