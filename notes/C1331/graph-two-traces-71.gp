\\ Exact two-trace identity for the marked six-letter action at 71.
\\ Run with gp -fq graph-two-traces-71.gp.
compose(g,h) = vector(6,i,g[h[i]]);
inverse(g) = vecsort(g,,1);
act(g) = matrix(5,5,i,j,(g[j]==i)-(g[6]==i));
check(b,s) = if(!b,error(s));
central(g) = (g==unitperm) - (1+5*(sum(i=1,6,g[i]==i)-1))/60;
exterior(a,idx) = matrix(#idx,#idx,i,j,matdet(vecextract(a,idx[i],idx[j])));
wedges(n) = { my(out=List()); forvec(v=vector(n,i,[1,5]),listput(out,v),2); Vec(out) };
verify_graph() = {
my(modulus=29,q='z); unitperm=[1,2,3,4,5,6];
axes=[5,0,1,4,2,3]; groupList=List();
forvec(v=vector(4,i,[0,4]),
  if((v[1]*v[4]-v[2]*v[3])%5==1,
    listput(groupList,vector(6,i,
      my(pt=axes[i],num,den,image);
      if(pt==5,num=v[1];den=v[3],num=v[1]*pt+v[2];den=v[3]*pt+v[4]);
      image=if(den%5,lift(Mod(num,5)/den),5);
      select(j->axes[j]==image,[1,2,3,4,5,6])[1]))));
group=Set(Vec(groupList)); check(#group==60,"group order");
sources=[[1,2,4,3,6,5],[2,3,1,6,4,5]]; slots=[3,1];
pairs=wedges(2); triples=wedges(3); check(#pairs==10 && #triples==10,"coordinates");
inverseGram=(matid(5)-matrix(5,5,i,j,1)/6);
shuffle=matrix(10,10,i,j,
  my(w=concat(triples[i],pairs[j]));
  if(#Set(w)==5,(-1)^sum(a=1,5,sum(b=a+1,5,w[a]>w[b])),0));
rawTest=matrix(5,60); tensor=matrix(10,10);
for(s=1,2,
  my(g=sources[s],w=slots[s]);
  for(n=1,60,
    my(h=group[n],weight=central(compose(inverse(g),h)),action=act(inverse(h)));
    rawTest[w,n]+=(h==g)-weight;
    my(mixed=q*inverseGram*action~+action*inverseGram, minors=exterior(mixed,pairs));
    for(i=1,10,
      my(t=triples[i],pos=setsearch(t,w));
      if(pos,
        my(other=select(a->a!=w,t));
        tensor[i,] -= weight*(-1)^(pos-1)*minors[setsearch(pairs,other),]))));
rawAverage=matrix(5,60); tensorAverage=matrix(10,10);
for(n=1,60,
  my(g=group[n],action=act(g),inv=inverse(g));
  tensorAverage+=exterior(action,triples)*tensor*exterior(action,pairs)~;
  for(j=1,60,
    my(dest=setsearch(group,compose(compose(g,group[j]),inv)));
    rawAverage[,dest]+=action*rawTest[,j]));
check(rawAverage==0,"unprojected minus projected orbit sum");
my(extra=(tensorAverage+6*(q-1)^2*shuffle)/(5*q^2+6*q+5));
my(entries=concat(Vec(extra)));
check(vector(#entries,i,entries[i]==subst(entries[i],q,0))==vector(#entries,i,1),"constant correction");
check(Set(vector(#entries,i,subst(entries[i],q,0)))==[-2,-1,0,1,2],"integral correction");
check(subst(5*q^2+6*q+5,q,Mod(71,modulus))==0,"vanishing of correction");
print("raw conjugation identity: 300 rational entries zero");
print("all 100 polynomial coordinates pass; signed scalar at 71: ",lift(-Mod(70,29)^2/10));
print("graph log from the two recorded orbit sums: ",lift(-8*Mod(81+63,29)));
}

verify_isogenies() = {
  my(u=ffgen(Mod(1,71)*('t^2+'t+1),'u),root=ellinit([5,21],u));
  my(a=ellisogeny(root,(1+0*u)*x+33),b=ellisogeny(root,(1+0*u)*x^2+37*x+11));
  my(target=ellinit(a[1],u),P=[u+4,60*u+12]);
  my(etaP=elladd(root,ellmul(root,P,8),[P[1]^71,P[2]^71]));
  my(left=ellmul(target,ellisogenyapply(a[2],P),5),right=ellisogenyapply(b[2],etaP));
  check(ellorder(root,P)==1653,"test point order");
  check(a[1][4..5]==[16,33] && b[1][4..5]==[36,67],"quotient models");
  check(left==[30^2*right[1],30^3*right[2]],"equality of the degree-75 maps");
  my(B=ellinit([5,21],71),transport=ellisogeny(B,Mod(1,71)*x-13));
  my(out=ellmul(ellinit(transport[1],71),ellisogenyapply(transport[2],ellmul(B,[1,13],30*8)),9));
  my(minimal=[(out[1]+192)/24^2,out[2]/24^3]);
  check(lift(out)==[39,38] && lift(minimal)==[20,32],"rational half-trace");
  check(ellorder(ellinit([0,-1,0,-77,289],71),minimal)==29,"minimal point order");
  print("split graph: degree-75 maps agree on an order-1653 point");
  print("minimal half-trace: ",lift(minimal),", order 29");
}
iferr(verify_graph();verify_isogenies(),err,print(err);quit(1));
