\\ Run from the Othello root with PARI/GP 2.17.3.
cluster_library_only=1;
read("notes/C1311/clustered-sextets.gp");
emit_ranks=getenv("C1311_FREE_ROW_RANKS")=="1";

probes(slots)={
  my(used=List(),out=vector(6));
  for(i=1,6,
    for(n=0,100,
      my(v=[[1,n],[1,n+1],[2,2*n+1]],x=vector(3,j,slots[i]*[-v[j][2],v[j][1]]~));
      if(sum(j=1,3,sum(k=1,#used,matdet(matconcat([x[j],used[k]]))==0))==0,
        for(j=1,3,listput(used,x[j]));out[i]=[v,x,n];break);
    );require(type(out[i])=="t_VEC","Could not separate projective test directions");
  );return(out);
};
evaluation(h,marks,digits)={
  my(row=vector(64,t,prod(i=1,6,marks[i][1][digits[i]][1+bittest(t-1,i-1)])));
  return(row*h);
};
image_columns(slots,rows)=matrix(6,12,i,j,rows[(j+1)\2,(i+1)\2]*slots[(j+1)\2][1+(i-1)%2,1+(j-1)%2]);
balanced_image(slots,rows)={
  my(im=image_cycle(slots,rows),bad=factor(content(im[2]))[,1],c=image_columns(slots,rows),scale=vector(6,i,1));
  for(a=1,#bad,
    my(p=bad[a],best=+oo,b,paired);
    for(t=0,63,my(ch=vector(6,i,2*i-1+bittest(t,i-1)),tr=vecextract(c,[1..6],ch),det=matdet(tr));
      if(det && valuation(det,p)<best,best=valuation(det,p);b=tr;paired=vector(6,i,4*i-1-ch[i])));
    my(m=b^(-1)*vecextract(c,[1..6],paired),w=vector(6));
    for(z=1,5,for(i=1,6,for(j=1,6,if(m[i,j],w[i]=min(w[i],w[j]+valuation(m[i,j],p))))));
    for(i=1,6,for(j=1,6,if(m[i,j],require(w[i]<=w[j]+valuation(m[i,j],p),"Invalid row potentials"))));
    my(lo=vecmin(w));for(i=1,6,scale[i]*=p^(w[i]-lo));
  );
  my(z=image_cycle(slots,matdiagonal(scale)*rows)[2]);
  require(content(z)==1,"Projection of connected image is imprimitive");
  return(z);
};
realize(slots,marks,digits,i,targets)={
  my(v=matrix(6,3),map=matrix(64,3));
  for(k=1,6,if(k!=i,my(x=marks[k][2][digits[k]]);v[k,]=[x[1]^2,x[1]*x[2],x[2]^2]));
  for(k=1,3,v[i,]=vector(3,j,j==k);my(im=image_cycle(slots,v));map[,k]=im[1]*im[2]);
  my(results=matrix(64,3),r=matinverseimage(map,targets));require(matsize(r)==[3,3] && map*r==targets,"Free-row realization");
  for(k=1,3,v[i,]=primitive(r[,k])~;results[,k]=balanced_image(slots,v);
    require(results[,k]==targets[,k] || results[,k]==-targets[,k],"Geometric target mismatch"));
  return(results);
};
example(label,slots)={
  my(h=satcols(matching_columns(slots)),marks=probes(slots),span=matrix(5,0),changes=List(),cycles=matrix(64,0),done=0);
  for(i=1,5,for(t=0,242,
    my(d=vector(6,k,1),n=t);for(k=1,6,if(k!=i,d[k]=1+n%3;n\=3));
    my(row=evaluation(h,marks,d));d[i]=2;
    my(fiber=matconcat([row~,evaluation(h,marks,d)~])~,w=matkerint(fiber));
    require(matsize(w)==[5,3],"Unexpected free-row rank");
    my(add=mathnf(matconcat([span,w])));
    if(add!=span,
      my(geometric=realize(slots,marks,d,i,h*w));cycles=matconcat([cycles,geometric]);span=add;
      my(k=matsize(span)[2]);listput(changes,[i,t,k,if(k==5,abs(matdet(span)),0)]);
    );
    if(span==matid(5),done=1;break);
  );if(done,break));
  require(done && mathnf(matinverseimage(h,cycles))==matid(5),"Global saturation");
  my(prop=proper_blocks(slots),olds=smith_nonzero(prop),res=hyperplane_index(central_words(slots,h),h,prop));
  if(emit_ranks,rank_job(Str(label,"-lower"),prop,sum(i=1,#olds,olds[i]%2));rank_job(Str(label,"-cycles"),cycles,5));
  return([label,[vecprod(olds),res],vector(6,i,marks[i][3]),Vec(changes),matsize(cycles)[2]]);
};
fixed_scores(frames,q,p)={
  my(j=matrix(64,5));for(i=1,64,j[i,]=test_row(frames,i-1)*central);
  my(w=matdiagonal(vector(64,i,p^sum(k=1,6,bittest(i-1,k-1)*q[k]))),b=mathnf((w*j)~));
  my(extent=-valuation(content(b^(-1)),p),fixed=vector(6));
  for(i=1,6,my(plane=matkerint(vecextract(j,[1,1+2^(i-1)],[1..5])));
    fixed[i]=-valuation(content(mathnf(plane~*b)^(-1)),p));
  return(concat([extent],fixed));
};
octet_rank()={
  my(rows=matrix(8,4),masks=select(z->hammingweight(z)==4,[1..254]),matrix_words=matrix(#masks,16));
  for(i=3,8,rows[i,]=vector(4,j,(i-3)^(j-1)));
  for(a=1,4,for(b=1,4,
    rows[1,]=vector(4,j,j==a);rows[2,]=vector(4,j,j==b);
    for(k=1,#masks,my(I=positions(masks[k],8),J=positions(255-masks[k],8));
      matrix_words[k,4*(a-1)+b]=matdet(vecextract(rows,I,[1..4]))*matdet(vecextract(rows,J,[1..4])));
  ));
  require(matrank(matrix_words)==10,"Eight-slot rational contraction kernel");
  return(matrank(matrix_words));
};
test()={
  my(f=pair_frames(2,[1,1,2]),g=vector(6,i,[1,0;[181,16,10,0,172,14][i],1]));
  my(missed=fixed_scores(g,[0,6,1,4,1,0],2));require(missed==[5,4,4,4,4,4,4],"Fixed-mark counterexample");
  my(out=[example("skew",weighted_slots(f,[3,3,6,6,7,7],2)),example("fixed-miss",weighted_slots(g,[0,6,1,4,1,0],2)),example("ternary",weighted_slots(pair_frames(3,[1,1,1]),[2,3,4,5,6,7],3))]);
  if(!emit_ranks,print("{\"octet_rational_span\":",octet_rank(),",\"fixed_miss_global_and_six_plane_weights\":",missed,",\"fields\":[\"fixture\",\"proper_and_hyperplane_plus_proper_indices\",\"probe_parameters\",\"selected_fibers_free_slot_ternary_word_rank_full_index\",\"balanced_cycles\"],\"fixtures\":",out,"}"));
};
iferr(test(),failure,print(failure);quit(1));
