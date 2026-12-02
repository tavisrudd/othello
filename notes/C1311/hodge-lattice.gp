\\ PARI/GP 2.17.3. Run from the Othello root. No external input.
\\ A subset of {1,...,10} is encoded by its binary mask.
masks(k) = select(m -> hammingweight(m)==k, [0..1023]);
wedge_sign(a,b) = (-1)^sum(i=0,9,bittest(a,i)*hammingweight(b%(2^i)));
demand(ok,msg) = if(!ok,error(msg));

\\ Compute the complete integral divisor lattice from the period lattice.
divisor_forms() = {
  my(h=matrix(5,4,i,j,1+(i==j)), t=[1,1,1,0;0,0,1,1;1,0,1,1;1,1,0,0]);
  my(g2=matconcat([h;h*t]),g3=matconcat([h;0*h]));
  my(periods=mathnf(matconcat([6*matid(10),3*g2,2*g3]))/6);
  my(pairs=masks(2),symmetric=concat(vector(5,i,vector(6-i,j,[i,i+j-1]))));
  my(values=matrix(45,15));
  demand(abs(matdet(periods))==1/6^4,"Glued period index");
  for(c=1,15,
    my(b=matrix(5,5),i=symmetric[c][1],j=symmetric[c][2]);
    b[i,j]=1; b[j,i]=1;
    my(alt=periods~*matconcat([0*b,b;-b,0*b])*periods);
    for(r=1,45,
      my(pair=select(k -> bittest(pairs[r],k-1),[1..10]));
      values[r,c]=alt[pair[1],pair[2]];
    );
  );
  my(scale=denominator(values),basis=scale*(mathnf((scale*values)~)^(-1))~);
  demand(abs(matdet(basis))==2^18*3^14,"Riemann-form index");
  demand(denominator(values*basis)==1,"Nonintegral wedge basis");
  return(values*basis);
};

\\ Each column maps the previous degree into the next by one cup product.
product_matrix(prev,forms,k) = {
  my(src=masks(2*k-2),dst=masks(2*k),pairs=masks(2));
  my(pos=vector(1024));
  for(i=1,#src,pos[1+src[i]]=i);
  my(output=vector(15));
  for(c=1,15,
    my(map=matrix(#dst,#src));
    for(r=1,#dst,for(j=1,#pairs,
      my(b=pairs[j],a=bitxor(dst[r],b));
      if(bitand(b,dst[r])==b,map[r,pos[1+a]]=wedge_sign(a,b)*forms[j,c]);
    ));
    output[c]=map*prev;
  );
  return(matconcat(output));
};

\\ Work in the original glued coordinates, without diagonalizing at two.
ranks_at(forms,p) = {
  my(dims=[1],basis=Mat(Mod(1,p)));
  for(k=1,5,
    basis=matimage(product_matrix(basis,forms,k));
    dims=concat(dims,matsize(basis)[2]);
  );
  return(dims);
};

\\ Elementary divisors of three primitive matchings in the full 16-word lattice.
pair_form(a,b) = {
  my(m=a^(-1)*[0,1;-1,0]*(b^(-1))~);
  return(m/content(m));
};
quartet(slots) = {
  my(matchings=[[1,2,3,4],[1,3,2,4],[1,4,2,3]],cols=matrix(16,3));
  for(c=1,3,
    my(m=matchings[c],a=pair_form(slots[m[1]],slots[m[2]]),b=pair_form(slots[m[3]],slots[m[4]]));
    for(r=0,15,
      my(v=vector(4,i,1+bittest(r,i-1)));
      cols[r+1,c]=a[v[m[1]],v[m[2]]]*b[v[m[3]],v[m[4]]];
    );
  );
  return(vecsort(select(n -> n>0,matsnf(mathnf(cols)))));
};

\\ Independent CM control: invariants are kernels of multiplication K (x) K -> K.
cm_pairs(p,trace_t,norm_t,ci,cj) = {
  my(ai=p^ci,aj=p^cj);
  return(matkerint([1,0,0,-norm_t*ai*aj;0,ai,aj,trace_t*ai*aj]));
};
cm_quartet(p,trace_t,norm_t) = {
  my(conductors=[2,0,3,1],ms=[[1,2,3,4],[1,3,2,4],[1,4,2,3]],cols=matrix(16,12));
  for(k=1,3,
    my(m=ms[k],a=cm_pairs(p,trace_t,norm_t,conductors[m[1]],conductors[m[2]]));
    my(b=cm_pairs(p,trace_t,norm_t,conductors[m[3]],conductors[m[4]]));
    for(r=0,15,
      my(i=1+bittest(r,m[1]-1)+2*bittest(r,m[2]-1));
      my(j=1+bittest(r,m[3]-1)+2*bittest(r,m[4]-1));
      for(u=1,2,for(v=1,2,cols[1+r,4*(k-1)+2*(u-1)+v]=a[i,u]*b[j,v]));
    );
  );
  return(vecsort(select(n -> n>0,matsnf(mathnf(cols)))));
};

check_all() = {
  my(forms=divisor_forms(),expected=[1,15,50,50,15,1]);
  my(d4=vecsort(select(n -> n>0,matsnf(mathnf(product_matrix(forms,forms,2))))));
  demand(d4==vector(50,i,1),"Codimension-two Smith form");
  my(ranks=vector(3,i,ranks_at(forms,[2,3,5][i])));
  for(i=1,3,demand(ranks[i]==expected,"Modular exterior rank"));
  my(binary=[[2,0;0,1],[1,0;1,2],[1,0;0,4],[1,0;2,4]]);
  my(star=[[1,0;0,9],[1,0;1,27],[1,0;2,81],[0,243;1,0]]);
  my(tripod=[[1,0;0,1],[1,0;0,2],[0,2;1,0],[1,0;1,2]]);
  my(q=vector(3,i,quartet([binary,star,tripod][i])));
  demand(q==[[1,2],[1,9],[1,1]],"Tree control");
  my(cm_tests=[[2,0,1],[2,1,1],[2,1,2],[3,1,1]]);
  my(cm=vector(4,i,cm_quartet(cm_tests[i][1],cm_tests[i][2],cm_tests[i][3])));
  for(i=1,#cm,demand(cm[i]==vector(6,j,1),"Mixed-conductor CM Smith form"));
  print("{\"degree_four_smith_ones\":",#d4,",\"primes\":[2,3,5],\"exterior_ranks\":",ranks,",\"quartet_smith_binary_star_tripod\":",q,",\"cm_quartet_unit_smith_counts\":",vector(#cm,i,#cm[i]),"}");
};
iferr(check_all(), failure, print(failure);quit(1));
quit;
