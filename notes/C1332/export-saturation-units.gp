\\ Provenance only: verifier does not rely on this bnf computation.
default(parisizemax,4000000000);
b=read("notes/C1332/work/bnf.txt");
f=fileopen("notes/C1332/saturation-units.txt","w"); filewrite(f,Str(b.fu)); fileclose(f);
quit
