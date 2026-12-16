compose(g,h) = vector(6,i,g[h[i]]);
inverse(g) = vecsort(g,,1);
act(g) = matrix(5,5,i,j,(g[j]==i)-(g[6]==i));
check(b,s) = if(!b,error(s));
central(g) = (g==unitperm) - (1+5*(sum(i=1,6,g[i]==i)-1))/60;
exterior(a,idx) = matrix(#idx,#idx,i,j,matdet(vecextract(a,idx[i],idx[j])));
wedges(n) = { my(out=List()); forvec(v=vector(n,i,[1,5]),listput(out,v),2); Vec(out) };
inversion_sign(w) = (-1)^sum(i=1,#w,sum(j=i+1,#w,w[i]>w[j]));
\\ Each oriented pair has coefficients -1 for x,y and q for y,x.
\\ Reversing both pair signs leaves the doubled contraction unchanged.
oriented_graph(q,triples,pairs) = {
  my(result=matrix(#triples,#pairs));
  for(k=0,5!-1,
    my(perm=numtoperm(5,k),orientation=inversion_sign(perm));
    for(first=0,1,for(second=0,1,
      my(word=[perm[1]+5*first,perm[2]+5*(1-first),
               perm[3]+5*second,perm[4]+5*(1-second),perm[5]]);
      my(xs=vecsort(select(x->x<=5,word)),ys=vecsort(select(x->x>5,word)));
      my(row=setsearch(triples,xs),col=setsearch(pairs,vector(2,j,ys[j]-5)));
      result[row,col]+=orientation*inversion_sign(word)*if(first,q,-1)*if(second,q,-1))));
  result/5!;
}
verify_graph() = {
my(modulus=89,q='z); unitperm=[1,2,3,4,5,6];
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
check(subst(5*q^2+6*q+5,q,Mod(257,modulus))==0,"vanishing of correction");
my(graph=oriented_graph(q,triples,pairs));
check(graph==(q-1)^2*shuffle/10,"direct oriented contraction in every coordinate");
my(residue=Mod(257,modulus),measured=subst(tensorAverage/60,q,residue));
my(graphAt257=subst(graph,q,residue),pivot=select(j->shuffle[1,j]!=0,[1..#pairs])[1]);
my(ratio=graphAt257[1,pivot]/measured[1,pivot]);
check(graphAt257==ratio*measured,"oriented graph versus trace tensor");
print([lift(ratio),lift(4*2*ratio)]);
}
iferr(verify_graph(),err,print(err);quit(1));
