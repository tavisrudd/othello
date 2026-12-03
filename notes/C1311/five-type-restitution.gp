\\ From the Othello root with PARI/GP 2.17.3.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");

\\ Identify copies of a binary variable; sum coefficients of words
\\ with the same number of second letters within each label.
identify(columns,counts)={
  my(size=prod(i=1,#counts,counts[i]+1),degree=vecsum(counts));
  my(out=matrix(size,matsize(columns)[2]));
  for(word=0,2^degree-1,
    my(row=0,stride=1,offset=0);
    for(i=1,#counts,
      my(bits=bitand(word>>offset,2^counts[i]-1));
      row+=stride*hammingweight(bits);stride*=counts[i]+1;offset+=counts[i]);
    out[row+1,]+=columns[word+1,]);
  return(out);
};

check_five()={
  my(types=[ray_slope(0,2),ray_slope(1,8),ray_slope(3,8),[0,-8;1,0],[2,-8;1,0]]);
  my(totals=vector(4),failures=List(),emit=getenv("C1311_FIVE_TYPE_RANKS")=="1");
  for(code=1,3^5-1,
    my(counts=vector(5,i,(code\3^(i-1))%3),n=vecsum(counts));
    if(n%2 || #select(a->a==2,counts)>3,next);
    my(slots=concat(vector(5,i,vector(counts[i],j,types[i]))));
    my(source=if(n==8,proper_blocks(slots),satcols(matching_columns(slots))));
    my(mat=identify(source,counts),factors=smith_nonzero(mat));
    my(poly=prod(i=1,5,sum(j=0,counts[i],'x^j)),rank=polcoef(poly,n/2)-polcoef(poly,n/2-1));
    require(#factors==rank,"Rational symmetric invariant rank");
    if(factors!=vector(rank,i,1),listput(failures,[counts,factors]));
    totals[n/2]++;
    if(emit && rank>0,
      my(supports=vector(matsize(mat)[2],j,select(i->mat[i+1,j]%2,[0..matsize(mat)[1]-1])));
      print("{\"expected\":",rank,",\"input\":{\"label\":\"profile-",code,"\",\"coordinate_count\":",matsize(mat)[1],",\"generators\":",supports,"}}"))
  );
  if(!emit,print("{\"profiles_by_slots\":",totals,",\"nonunit_profiles\":",Vec(failures),"}"));
};
iferr(check_five(),failure,print(failure);quit(1));
