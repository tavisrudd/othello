\\ Exact Smith controls. Run from the Othello root using PARI/GP 2.17.3.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");

\\ Two independent implementations consume the raw columns: integer Smith
\\ reduction here, and native binary reduction on the optional emitted jobs.
emit_rank(label,columns,expected)={
  my(n=matsize(columns)[1]);
  my(supports=vector(matsize(columns)[2],i,select(j->columns[j+1,i]%2,[0..n-1])));
  print("{\"expected\":",expected,",\"input\":{\"label\":\"",label,"\",\"coordinate_count\":",n,",\"generators\":",supports,"}}");
};

double_quartet(types,rows,defect,emit)={
  my(slots=vector(8,i,types[(i+1)\2]), allslots=[1..8]);
  my(pairs=matching_columns(slots),surface=image_cycle(types,rows)[2],one=List());
  for(mask=0,15,
    my(ids=vector(4,i,2*i-1+bittest(mask,i-1)), rest=select(i->!setsearch(Set(ids),i),allslots));
    my(mates=matching_columns(vector(4,i,slots[rest[i]])));
    for(j=1,matsize(mates)[2],listput(one,box(surface,mates[,j],ids,rest))));
  my(once=matconcat([pairs,matconcat(Vec(one))]),left=[1,3,5,7],right=[2,4,6,8]);
  my(twice=matconcat([once,box(surface,surface,left,right)]));
  my(factors=[smith_nonzero(pairs),smith_nonzero(once),smith_nonzero(twice)]);
  my(want=[concat(vector(12,i,1),[defect,defect^2]),concat(vector(13,i,1),[defect]),vector(14,i,1)]);
  require(factors==want,"Doubled quartet Smith factors");
  if(emit,emit_rank("divisors",pairs,12);emit_rank("one-surface",once,13);emit_rank("two-surfaces",twice,14));
  return(factors);
};

run()={
  my(binary=[[2,0;0,1],[1,0;1,2],[1,0;0,4],[1,0;2,4]]);
  my(star=vector(4,i,ray_slope([0,1,2,-1][i],3^[2,3,4,5][i])));
  my(emit=getenv("C1311_FOUR_TYPE_RANKS")=="1");
  my(b=double_quartet(binary,[1,1;1,-1;1,0;0,1],2,emit));
  my(s=double_quartet(star,veronese(star,2),9,0));
  if(!emit,print("{\"multiplicities\":[2,2,2,2],\"binary_smith\":",b,",\"ternary_smith\":",s,"}"));
};
iferr(run(),failure,print(failure);quit(1));
