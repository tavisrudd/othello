\\ Integral pairs and products of pairs for the CM surface with fifth-root action.
require(ok, message) = if(!ok, error(message));
matchingList(slots) = {
  if(!#slots, return([[]]));
  my(answer=List());
  for(j=2,#slots,
    my(rest=select(v->v!=slots[1] && v!=slots[j],slots));
    foreach(matchingList(rest), smaller,
      listput(answer,concat([[slots[1],slots[j]]],smaller))));
  Vec(answer)
};
letters(number,length) = vector(length,i,1+(number-1)\4^(length-i)%4);
partnerRows(word,matching) = vector(#matching,j,4*(word[matching[j][1]]-1)+word[matching[j][2]]);
productBlock(pairs,words,matching) = {
  my(indices=vector(#words,k,partnerRows(words[k],matching)));
  my(choices=vector(4^#matching,k,letters(k,#matching)));
  matrix(#words,#choices,k,h,prod(j=1,#matching,pairs[indices[k][j],choices[h][j]]))
};
\\ Independent graded special fibre with uniformizer z = zeta - zeta^-1.
\\ A word contributes only when its two labels on each edge sum to 3+j.
gradedSmithRanks(n,matchings) = {
  my(words=vector(4^n,k,letters(k,n)), choices=vector(4^(n/2),k,letters(k,n/2)));
  vector(3*n/2+1,h,
    my(total=3*n/2+h-1);
    my(rows=select(w->vecsum(w)-n==total,words));
    my(cols=select(d->vecsum(d)-n/2==h-1,choices));
    my(C=matrix(#rows,#matchings*#cols,k,l,
      my(m=matchings[1+(l-1)\#cols], d=cols[1+(l-1)%#cols], w=rows[k]);
      prod(j=1,n/2,if(w[m[j][1]]+w[m[j][2]]==4+d[j],(-1)^(w[m[j][1]]-1),0))));
    my(smith=select(v->v!=0,matsnf(C)));
    require(smith==vector(#smith,i,1),"Nonunit elementary divisor in a graded block");
    if(emitBinary && #smith<=15,
      my(colsBinary=vector(matsize(C)[2],j,select(i->C[i+1,j]%2,[0..#rows-1])));
      print("{\"expected\":",#smith,",\"input\":{\"label\":\"cm-",n,"-",total,"\",\"coordinate_count\":",#rows,",\"generators\":",colsBinary,"}}"));
    #smith)
};
run(n,pairs) = {
  my(words=vector(4^n,k,letters(k,n)), matchings=matchingList([1..n]));
  my(G=matconcat(vector(#matchings,j,productBlock(pairs,words,matchings[j]))));
  my(expected=binomial(n,n/2)^2, rank=matrank(Mod(G,5)));
  my(graded=gradedSmithRanks(n,matchings));
  require(rank==expected && vecsum(graded)==rank,"The two modular tests must attain the rational dimension");
  if(n==4,require(select(x->x!=0,matsnf(G))==vector(expected,i,1),"Four-slot Smith factors"));
  print1("{\"slots\":",n,",\"shape\":",matsize(G),",\"rank_at_5\":",rank,",\"graded_smith_unit_counts\":",graded,"}")
};
S=[0,0,0,-1;1,0,0,-1;0,1,0,-1;0,0,1,-1];
tensor=matrix(16,16,i,j,S[1+(i-1)\4,1+(j-1)\4]*S[1+(i-1)%4,1+(j-1)%4]);
pairs=matkerint(tensor-matid(16));
require(matsize(pairs)==[16,4],"Rank of integral pair lattice");
emitBinary=(getenv("CM_SURFACE_BINARY")=="1");
if(emitBinary,foreach([4,6],n,gradedSmithRanks(n,matchingList([1..n])));quit);
print1("{\"pair_rank\":4,\"tests\":[");
run(4,pairs);
print1(",");
run(6,pairs);
print("]}");
