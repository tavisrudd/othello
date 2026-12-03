read("notes/C1313/trace-ideal.gp");

\\ Socle forms of F7[z]/(z^6); elementary wedges use ascending factor and power.
socleDivisors(n)={
  my(result=List());
  for(i=0,n-1,for(j=i,n-1,for(t=0,5,
    if(i==j && t%2,next);
    my(form=List(),deg=vector(n,k,(k==i+1)+(k==j+1)));
    for(a=0,5-t,my(b=5-t-a);if(i==j && a>=b,next);
      listput(form,[2^(6*i+a)+2^(6*j+b),(-1)^b]));
    listput(result,[Vec(form),deg,5-t,[i,j,t]]))));
  Vec(result)
};
\\ GP passes function arguments by value; use the global lists for collecting products.
cmBlocks=0;
fieldPairs=0;
cmVisit(L,profile,start,form,deg,grade,left,labels)={
  if(!left,listput(cmBlocks[grade+1],[form,labels]);return());
  for(i=start,#L,my(nextdeg=deg+L[i][2]);
    if(vecmin(profile-nextdeg)>=0,
       my(f=wedge(form,L[i][1]));if(#f,cmVisit(L,profile,i,f,nextdeg,grade+L[i][3],left-1,concat(labels,[L[i][4]])))));
};
checkFieldBasis()={
  my(root=Mod(x,polcyclo(7)),z=root-1/root,pol=minpoly(z,'y));
  require(poldegree(pol)==6 && lift(Mod(pol,7))=='y^6, "bad uniformizer polynomial");
  require(valuation(polcoef(pol,0),7)==1, "uniformizer polynomial must be Eisenstein");
  my(g=Mod('y,pol));
  fieldPairs=vector(6,t,matrix(6,6,a,b,polcoef(lift(g^(a+t-2)*(-g)^(b-1)),5)%7));
  for(t=0,5,for(a=0,5,for(b=0,5,
    my(value=polcoef(lift(g^(a+t)*(-g)^b),5));
    require((value-if(a+b+t==5,(-1)^b,0))%7==0,"field coefficient disagreement"))));
};
\\ Evaluate on an ordered tuple of test vectors by alternating contractions.
\\ This independent calculation uses the genuine field coefficients and no wedge masks.
alternatingValue(word,labels,k)={
  if(k==0,return(1));
  my(label=labels[k],value=0);
  for(a=1,#word-1,if(word[a]\6!=label[1],next);
    for(b=a+1,#word,if(word[b]\6!=label[2],next);
      my(c=fieldPairs[label[3]+1][1+word[a]%6,1+word[b]%6]);
      if(c,
        my(rest=vector(#word-2,i,word[i+(i>=a)+(i>=b-1)]));
        value+=(-1)^(a+b-3)*c*alternatingValue(rest,labels,k-1))));
  value%7
};
cmRank(profile)={
  my(n=#profile,k=vecsum(profile)/2,L=socleDivisors(n),target=hodgeRank(profile),counts=vector(5*k+1),ranks=counts,smith=List(),minors=List());
  cmBlocks=vector(5*k+1,j,List());
  cmVisit(L,profile,1,[[0,1]],vector(n),0,k,[]);
  for(g=1,#cmBlocks,
    my(entries=Vec(cmBlocks[g]),block=apply(x->x[1],entries));counts[g]=#block;if(!#block,next);
    my(rows=Set(concat(apply(col->apply(entry->entry[1],col),block))),M=matrix(#rows,#block));
    for(j=1,#block,foreach(block[j],entry,M[setsearch(rows,entry[1]),j]=entry[2]));
    if(getenv("CM_CUBE_MATRICES")=="1",print(vector(#rows,i,Vec(M[i,]))));
    my(indices=matindexrank(Mod(M,7)),ir=indices[1],ic=indices[2]);
    my(words=vector(#ir,i,select(j->bittest(rows[ir[i]],j),[0..6*n-1])));
    my(rebuilt=matrix(#ir,#ic,i,j,alternatingValue(words[i],entries[ic[j]][2],k)));
    my(det=lift(matdet(Mod(rebuilt,7))));
    require(det!=0 && Mod(rebuilt-vecextract(M,ir,ic),7)==0,"independent alternating minor failed");
    listput(minors,[g-1,#ir,det]);
    ranks[g]=matrank(Mod(M,7));my(diag=select(x->x>0,matsnf(mathnf(M))));listput(smith,[g-1,#diag,select(x->x>1,diag)]));
  require(target==288 && vecsum(ranks)==target,"rank below rational target");
  foreach(Vec(smith),row,require(ranks[row[1]+1]==row[2] && #select(x->x!=2,row[3])==0,"unexpected Smith factors"));
  if(getenv("CM_CUBE_MATRICES")=="1",return());
  print(Str("{\"profile\":",profile,",\"target\":",target,",\"columns\":",counts,",\"ranks\":",ranks,",\"smith\":",Vec(smith),",\"unit_minors\":",Vec(minors),",\"rank\":",vecsum(ranks),"}"));
};
iferr(checkFieldBasis();cmRank([3,3,2]),e,print(e);quit(1));
quit;
