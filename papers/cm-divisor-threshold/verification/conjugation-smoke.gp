\\ Exact selector smoke test: the main 14 fields and four closeout fields.
read("trace-ideal.gp");
{
my(extra=[polcompositum(x^3-x^2-3*x+1,x^2+2)[1],polcompositum(x^3-x^2-6*x-2,x^2+2)[1],polcompositum(x^3-6*x+2,x^2+1)[1],polcompositum(x^3-10*x-10,x^2+1)[1]]);
foreach(fields,f,complexConjugation(nfinit(f[2]),f[2]));
foreach(extra,p,complexConjugation(nfinit(p),p));
require(#fields==14 && #extra==4, "unexpected field count");
print("exact conjugation selection: 18 fields OK");
}
