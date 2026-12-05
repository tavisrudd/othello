read("notes/C1349/scan/model.gp");
rows = List(); odd_count = 0; seed_count = 0;
torsion_witness(E,N) = {
 my(x='x);
 forprime(p=2,97,if(p!=7 && N%p,
   my(d=Mod(p,7),s=[2,Mod(ellap(E,p),7),0,0,0,0],f=1);
   for(k=2,5,s[k+1]=s[2]*s[k]-d*s[k-1]);
   for(j=0,2,f*=1+d-d^(j-2)*s[6-2*j]);
   if(f,return([p,ellap(E,p),lift(f)]))));
 error("no torsion-exclusion witness found");
};
row(u,s,t) = {
 my(z=parameter(u),w=729/z,E=ellminimalmodel(curve(z)),N=ellglobalred(E)[1],L=lfunsympow(E,5));
 if(Mod(u,23)!=Mod(7*s,23) || Mod(u,97)!=Mod(7*t,97),error("incorrect marking"));
 if(N==176,seed_count++;return());
 if(L[6]==-1,odd_count++;return());
 if(L[6]!=1 || denominator(E.j)==1,error("unexpected sign or j"));
 listput(rows,[L[5],N,u,z,w,s,t,torsion_witness(E,N),E[1..5]]);
};
