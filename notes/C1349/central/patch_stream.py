"""Patch pinned SYMPOW to time explicit endpoint and high-only ranges."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
source = root / "compute.c"
code = source.read_text()
code = code.replace(
    '#include "sympow.h"',
    """#include "sympow.h"
#include <float.h>
#include <stdint.h>

extern void pilot_check_point_order_factors(void);
extern int64_t pilot_native_trace(uint32_t prime);
extern double pilot_sym5_prime(uint32_t prime, int32_t trace);
extern double pilot_sym5_prime_power(uint32_t prime, int32_t trace, uint32_t exponent);""",
)
code = code.replace(
    "{if ((C4C6LL)",
    """{if (p >= 5 && p <= 47 && COND0 % p != 0)
  {
    llint trace = pilot_native_trace((uint32_t)p);
    if (trace != ec_ap(Ec4, Ec6, p)) errorit("Native Ergodis trace mismatch");
    return trace;
  }
  if ((C4C6LL)""",
)
if "pilot_native_trace((uint32_t)p)" not in code:
    raise SystemExit("trace injection failed")
code = code.replace(
    "llint NEXT,pi,multpi,*auxp,PMAX,PSIZE=1000000,NUM_PRIMES;",
    """llint NEXT,pi,multpi,*auxp,PSIZE=500000,NUM_PRIMES;
 const char *prefix = getenv("PILOT_PREFIX");
 const char *window = getenv("PILOT_HIGH_START");
 const llint high = window ? atoll(window) : 0;
 const char *start_argument=getenv("PILOT_PRIME_START");
 const char *stop_argument=getenv("PILOT_PRIME_STOP");
 const int small_only=getenv("PILOT_SMALL_ONLY")!=NULL;
 const int ranged=high || start_argument || stop_argument;
 if (prefix) {lim = atoll(prefix); BAK = lim;}
 const llint prime_start=high ? high : start_argument ? atoll(start_argument) : 0;
 const llint prime_stop=stop_argument ? atoll(stop_argument) : lim+1;
 if (lim<1000000 || lim>1890058240 || prime_start<0 || prime_stop<=prime_start ||
     prime_stop>lim+1 || (small_only && ranged) || (high && (high<lim/2 || start_argument)))
     errorit("Invalid timing range");
 printf("STREAM cutoff=%lli prime_start=%lli prime_stop=%lli small_only=%d sums=%d\\n",
        lim,prime_start,prime_stop,small_only,NUM_SUMS);
 fflush(stdout);""",
)
at = code.index(" NUM_PRIMES=(llint)")
end = code.index("\n\n", at)
code = code[:at] + """ NUM_PRIMES=0;
 while (PRIMES[NUM_PRIMES] <= SQBND) NUM_PRIMES++;
 SQBND+=2;""" + code[end:]
code = code.replace(
    "for (s=0;s<NUM_PRIMES;s++) make_primep_coeffs(s,PRIMES[s],BOUND);",
    "if (!high) for (s=0;s<NUM_PRIMES;s++) make_primep_coeffs(s,PRIMES[s],BOUND);",
)
code = code.replace(
    """for (s=0;s<NUM_PRIMES;s++)
   iterate(PRIMES[s],s,1,coeff_primepower[s][1],QD_one_array);""",
    """if (ranged) BOUND=SQBND-1;
 if (!high) for (s=0;s<NUM_PRIMES;s++)
   iterate(PRIMES[s],s,1,coeff_primepower[s][1],QD_one_array);
 if (ranged)
 {
   BOUND=lim;
   for(S=0;S<NUM_SUMS;S++) QD_copy(w[S],QD_zero,SUM[S]);
 }
 s=NUM_PRIMES;""",
)
code = code.replace(
    "get_weight(1,SUM[S],S);",
    "if (!high) get_weight(1,SUM[S],S); else QD_copy(w[S],QD_zero,SUM[S]);",
)
at = code.index(" pi=PRIMES[s];")
end = code.index("  get_large_coeffs(pi,ptotal);", at)
code = code[:at] + """ ptotal=0;
 llint first=prime_start>PRIMES[s] ? prime_start : PRIMES[s];
 if (!small_only) for (llint base=first;base<prime_stop;base+=PSIZE)
 {
   llint stop=base+PSIZE;
   int segment_count=get_primes_ll(base,PSIZE,auxp);
   for (pnum=0;pnum<segment_count && (pi=auxp[pnum])<stop && pi<prime_stop && pi<=BOUND;pnum++)
   {
   ptotal++;
""" + code[end:]
code = code.replace("while (multpi<BOUND)", "while (multpi<=BOUND)")
at = code.index(" if (MODDEG)\n", code.index("   ptotal++;"))
code = code[:at] + """  if ((base-first) % 5000000 == 0)
    {printf("STREAM segment_start=%lli primes=%d partial=%.17g\\n", base,ptotal,SUM[0][0]); fflush(stdout);}
 }
 printf("STREAM large_primes=%d\\n",ptotal);
 for(S=0;S<NUM_SUMS;S++) printf("STREAM sum[%d]=%.17g\\n",S,SUM[S][0]);
""" + code[at:]
code = code.replace(
    "for (j=1;j<=n;j++) QD_copy(w[S],v2.coeff[j],coeff_primepower[s][j][S]);",
    """for (j=1;j<=n;j++) QD_copy(w[S],v2.coeff[j],coeff_primepower[s][j][S]);
   if (sp==5 && w[S]==1 && p>=5 && p<=47 && COND0%p!=0)
   {
     int32_t trace=pilot_native_trace((uint32_t)p);
     llint power=p;
     for (j=1;j<=n && power<=5000;j++,power*=p)
     {
       double exact=pilot_sym5_prime_power((uint32_t)p,trace,(uint32_t)j);
       if (coeff_primepower[s][j][S][0] != exact)
         errorit("Native symmetric fifth prime-power coefficient mismatch");
     }
   }""",
)
code = code.replace(
    "else pth_coeff_from_ap(w[S],p,ap,SYMPOW[whi[S]],coeff_primepower[0][1][S]);",
    """else
  {
    if (w[S]!=1 || SYMPOW[whi[S]]!=5)
      errorit("Pilot requires one-limb symmetric fifth power");
    QD *coefficient = &coeff_primepower[0][1][S];
    pth_coeff_from_ap(1,p,ap,5,*coefficient);
    double native=pilot_sym5_prime((uint32_t)p,(int32_t)ap);
    double a=Abs((double)ap), q=(double)p, a2=a*a;
    double rounding_scale=a*(a2*a2+4.0*q*a2+3.0*q*q);
    if (Abs(native-(*coefficient)[0]) > 16.0*DBL_EPSILON*rounding_scale)
      errorit("Native and SYMPOW large-prime coefficient mismatch");
    (*coefficient)[0]=native;
  }""",
)
code = code.replace(
    " if (!HECKE) IFACT_INIT(lim+1+Sqrt(4*lim));",
    """ if (!HECKE) IFACT_INIT(lim+1+Sqrt(4*lim));
 if (getenv("PILOT_FACTOR_CONTROL") != NULL)
 {
   pilot_check_point_order_factors();
   const llint trace_a=ec_do(94775777), trace_b=ec_do(793193719);
   if (trace_a!=3993 || trace_b!=36689)
     errorit("Point-counting trace disagrees with the independent control");
   printf("STREAM point_order_controls=5 trace_94775777=%lli trace_793193719=%lli\\n",
          trace_a,trace_b);
 }""",
)
source.write_text(code)

# Return the actual segment size so the iterator does not rely on lookahead
# finding another prime beyond a segment boundary.
header = root / "sympow.h"
header.write_text(header.read_text().replace(
    "void get_primes_ll(llint,llint,llint*);",
    "int get_primes_ll(llint,llint,llint*);",
))
utilities = root / "util.c"
utilities.write_text(utilities.read_text().replace(
    "void get_primes_ll(llint st,llint sz,llint *A)",
    "int get_primes_ll(llint st,llint sz,llint *A)",
).replace(
    "free(auxp);}",
    "free(auxp); return (int)(B-A)+k;}",
))

# Keep discriminant factorisation intact. Only the elliptic point-order
# callers use ifactor in the pinned upstream source.
factor = root / "factor.c"
factor_code = factor.read_text().replace('#include "sympow.h"', '#include "sympow.h"\n#include <stdint.h>')
old_start = factor_code.index("static int is_power(")
old_end = factor_code.index("static int is_square(", old_start)
factor_code = factor_code[:old_start] + factor_code[old_end:]
old_start = factor_code.index("void ifactor(")
replacement = Path(__file__).with_name("factor_point_order.c").read_text()
factor.write_text(factor_code[:old_start] + replacement)
