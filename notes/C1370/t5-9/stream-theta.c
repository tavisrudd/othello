/* One finite theta sum using the deployed PARI inverse-Mellin kernel.
 * No conductor inference, cutoff selection, tail claim, quadrature or L-value.
 * Inputs: exact integer coefficient vector a, initialized kernel K, integer
 * cutoff M, positive scale=(x/sqrt(N))^(1/2), integer bit precision B.
 * Returns sum_{1<=n<=M} a[n] gammamellininvrt(K,scale*sqrt(n),B).
 * The existing a vector remains resident; no dense sqrt/kernel table is made.
 * Caller must initialize K and scale at adequate precision for the intended sum.
 * B is per-kernel absolute accuracy, not a bound on total summation error.
 *
 * Deterministic small replay (repository root; build output is deliberately /tmp):
 * P=$(nix eval --raw nixpkgs#pari.outPath)
 * cc -O2 -fPIC -shared -I"$P/include" notes/C1370/t5-9/stream-theta.c -L"$P/lib" \
 *    -Wl,-rpath,"$P/lib" -lpari -o /tmp/c1370-stream-theta.so
 * timeout 60 nix shell nixpkgs#pari --command gp -q <<'GP'
 * default(parisizemax,256000000);
 * default(nbthreads,1);
 * default(realbitprecision,192);
 * install("c1370_stream_theta","GGGGG",,"/tmp/c1370-stream-theta.so");
 * L=lfunsympow(ellinit([1,0,1,17,-37]),3);
 * for(j=1,2,x=j; M=lfunthetacost(L,x); a=lfunan(L,M); \
 *   K=gammamellininvinit(L); scale=sqrt(x/sqrt(L[5])); \
 *   z=c1370_stream_theta(a,K,M,scale,160); w=lfuntheta(L,x); \
 *   if(abs(z-w)>2^-140,error("theta mismatch")); \
 *   print("sample=",j," cutoff=",M," agrees_bits=140"));
 * if(c1370_stream_theta([0,0,0],gammamellininvinit(L),3,1.,160)!=0, \
 *   error("zero-skip control failed"));
 * print("zero_skip=pass");
 * quit;
 * GP
 */
#include <pari/pari.h>

GEN
c1370_stream_theta(GEN a, GEN K, GEN cutoff, GEN scale, GEN bits)
{
  pari_sp av = avma;
  GEN sum = gen_0;
  long n, M, B, prec;
  if (typ(a) != t_VEC && typ(a) != t_COL)
    pari_err_TYPE("c1370_stream_theta [coefficient vector]", a);
  if (typ(cutoff) != t_INT || typ(bits) != t_INT)
    pari_err_TYPE("c1370_stream_theta [integer cutoff/bits]", cutoff);
  M = itos(cutoff); B = itos(bits);
  if (M < 0 || M >= lg(a))
    pari_err_DOMAIN("c1370_stream_theta", "cutoff", ">= vector length", cutoff, stoi(lg(a)));
  if (B < 32 || B > 1000000)
    pari_err_DOMAIN("c1370_stream_theta", "bits", "outside", bits, stoi(32));
  if ((typ(scale) != t_REAL && typ(scale) != t_INT && typ(scale) != t_FRAC)
      || gsigne(scale) <= 0)
    pari_err_TYPE("c1370_stream_theta [positive real scale]", scale);
  prec = nbits2prec(B + 32);
  for (n = 1; n <= M; ++n)
  {
    GEN an = gel(a,n);
    if (typ(an) != t_INT)
      pari_err_TYPE("c1370_stream_theta [exact integer coefficient]", an);
    if (signe(an))
    {
      GEN root = sqrtr(utor((ulong)n, prec));
      GEN term = gammamellininvrt(K, gmul(scale,root), B);
      sum = gadd(sum, gmul(an,term));
    }
    if ((n & 63) == 0) sum = gerepileupto(av, sum);
  }
  return gerepileupto(av, sum);
}
