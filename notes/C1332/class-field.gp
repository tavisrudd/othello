\\ Class computation; unconditional certification is a separate slow command.
default(parisizemax,4000000000); default(parisize,500000000); setrand(1);
p=read("notes/C1332/character-polynomial.txt");
b=bnfinit(p,1); out=fileopen("notes/C1332/work/bnf.txt","w"); filewrite(out,Str(b)); fileclose(out);
print("PARI=",version()); print("signature=",b.sign); print("disc=",factor(b.disc)); print("class-number-GRH=",b.no); print("class-invariants-GRH=",b.cyc);
quit
