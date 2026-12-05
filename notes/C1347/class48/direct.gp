\\ Run from this directory. Use one thread and the marked compositum.
default(parisizemax,800000000);
default(nbthreads,1);
setrand(1);
read("fields.gp");
default(debug,2);
{
  my(b=bnfinit(M48model,0));
  if(b.disc!=-2^64*7^49*11^36 || b.sign!=[6,21],error("wrong model"));
  if(b.no!=prod(i=1,#b.cyc,b.cyc[i]),error("class-group presentation"));
  print("CLASS_NUMBER ",b.no);
  print("INVARIANTS ",b.cyc);
  print("SEVEN_VALUATIONS ",apply(a->valuation(a,7),b.cyc));
}
