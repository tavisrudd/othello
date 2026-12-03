\\ ranks modulo small primes of the divisor-product span in the Kunneth profiles
\\ (1,...,1) and (2,1,...,1), generated row by row and reduced in chunks, so that the
\\ six- and five-factor profiles of codimension three fit in a small memory budget.
\\ Run from the verification directory with CM_DIVISOR_LIBRARY=1.
read("trace-ideal.gp");
kron(u,v) = concat(vector(#u,i,u[i]*v));
\\ One row of the product matrix. P: mixed pair lattice (36 x 6), B: single-factor lattice (36 x 3).
\\ Singleton profile on m slots: columns = perfect matchings x one basis tensor per edge.
singletonRow(P,matchings,w) = {
  concat(vector(#matchings,q,
    my(v=[1]); foreach(matchings[q],e, v=kron(v,P[6*(w[e[1]]-1)+w[e[2]],])); v))
};
\\ Profile (2,1,...,1) on k singleton slots, row indexed by s<t on the first factor and a word w.
\\ Columns of the first kind: (divisor on the first factor) x (matching of the k slots).
\\ Columns of the second kind: two mixed divisors from the first factor to slots a<b, antisymmetrized,
\\ x (matching of the remaining slots). Global signs of columns are dropped.
doubleRow(P,B,k,matchings,restMatchings,s,t,w) = {
  my(first=concat(vector(#matchings,q,
    my(v=B[6*(s-1)+t,]); foreach(matchings[q],e, v=kron(v,P[6*(w[e[1]]-1)+w[e[2]],])); v)));
  my(second=List(), count=0);
  for(a=1,k, for(b=a+1,k,
    count++;
    my(ps=P[6*(s-1)+w[a],], pt=P[6*(t-1)+w[a],], qs=P[6*(s-1)+w[b],], qt=P[6*(t-1)+w[b],]);
    my(head=kron(ps,qt)-kron(pt,qs));
    foreach(restMatchings[count],matching,
      my(v=head); foreach(matching,e, v=kron(v,P[6*(w[e[1]]-1)+w[e[2]],])); listput(second,v))));
  concat(first,concat(Vec(second)))
};
word(number,length) = vector(length,i,1+(number-1)\6^(length-i)%6);
matchingsOf(slots) = {
  if(!#slots, return([[]]));
  my(answer=List());
  for(j=2,#slots,
    my(rest=select(v->v!=slots[1] && v!=slots[j],slots));
    foreach(matchingsOf(rest), smaller, listput(answer,concat([[slots[1],slots[j]]],smaller))));
  Vec(answer)
};
\\ Ranks modulo each prime, reducing chunks of rows against a running row-echelon basis.
streamRanks(rowOf,rowCount,primes,target) = {
  my(basis=vector(#primes,i,0), ranks=vector(#primes), chunk=400);
  forstep(start=1,rowCount,chunk,
    my(block=matconcat(vector(min(chunk,rowCount-start+1),i,rowOf(start+i-1))~));
    for(i=1,#primes, if(ranks[i]<target,
      my(stack=if(ranks[i],matconcat([basis[i];block]),block));
      basis[i]=lift(matimage(Mod(stack~,primes[i])))~;
      ranks[i]=matsize(basis[i])[1])));
  ranks
};
profileRanks(lattices,profile,primes) = {
  my(B=lattices[1], P=lattices[2], target=hodgeRank(profile), k=#profile-1);
  if(profile[1]==1,
    my(m=#profile, matchings=matchingsOf([1..m]));
    return([target, streamRanks(n->singletonRow(P,matchings,word(n,m)),6^m,primes,target)]));
  my(matchings=matchingsOf([1..k]), rest=List(), pairs=List());
  for(a=1,k, for(b=a+1,k, listput(rest,matchingsOf(select(v->v!=a && v!=b,[1..k])))));
  for(s=1,6, for(t=s+1,6, listput(pairs,[s,t])));
  [target, streamRanks(n->my(st=pairs[1+(n-1)\6^k]); doubleRow(P,B,k,matchings,Vec(rest),st[1],st[2],word(1+(n-1)%6^k,k)),
     15*6^k,primes,target)]
};
{
my(labels=["zeta7","disc148-sqrt-3","zeta9"], only=getenv("CM_DIVISOR_ONLY"), small=getenv("CM_DIVISOR_SMALL")=="1", done=0);
my(profiles=if(small,[[1,1,1,1],[2,1,1]],[[1,1,1,1],[2,1,1],[2,1,1,1,1],[1,1,1,1,1,1]]));
print1("{\"schema\":1,\"fields\":[");
foreach(fields,f, if(#select(l->l==f[1],labels) && (!only || only==f[1]),
  my(data=fieldData(f[2]), lattices=pairLattices(data[1]));
  my(primes=vecsort(concat([2,3,1000003],factor(data[2].disc)[,1]~),,8));
  print1(if(done,",\n",""),"{\"label\":\"",f[1],"\",\"real_disc\":",data[2].disc,",\"primes\":",primes,",\"profiles\":[");
  for(i=1,#profiles, my(result=profileRanks(lattices,profiles[i],primes));
    print1(if(i>1,",",""),"{\"profile\":",profiles[i],",\"hodge_rank\":",result[1],",\"ranks\":",result[2],"}"));
  print1("]}");
  done=1));
print("]}");
}
