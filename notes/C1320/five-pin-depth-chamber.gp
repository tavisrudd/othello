read("notes/C1320/decet-unit-chart.gp");
read("notes/C1320/ternary-decet-words.gp");

\\ Use the affine chart routines at the labelled, nonconsecutive marks.
chart_basis(slots) = {
  my(H = mp_basis(slots,test_slopes,apply(w->w*sample,slot_weights)));
  my(rows = Vec(matindexrank(Mod(H,chart_prime))[1]));
  [H*vecextract(H,rows,[1..#rows])^-1,rows,chart_weights(slots)]
};

chart_association(spec) = {
  mp_det(spec[3],[1..1024],test_slopes,vector(10))
};

fc_quartic() = { [[],[],mp_rows(test_slopes,[],[],[])] };

fc_joint_rows(pins, parameters) = {
  my(free = setminus([1..10],pins));
  vector(10,i,
    my(t = test_slopes[i], j = setsearch(free,i));
    if(j,concat(parameters[3*j-2..3*j],[7-t,14*t-8]),[1,t,t^2,0,0]))
};

fc_fibre(weights, sample) = {
  my(pins = [1,4,7,8,9], depths = apply(w->w*sample,weights));
  my(A = matconcat(vector(9,j,
    mp_det(fc_joint_rows(pins,vector(15,k,k==j)),[1..1024],test_slopes,depths))));
  if(matrank(A)!=9,error("unexpected rational fibre rank"));
  my(H = A*(mathnf(A~)~)^-1, R = Vec(matindexrank(Mod(H,3))[1]));
  if(#R!=9,error("fibre word chart needs a unit pivot"));
  my(T = vecextract(A,R,[1..9])^-1);
  concat([fc_quartic()],vector(9,j,
    my(v = T[,j], integral = Vec(v*denominator(v)));
    [pins,[1],fc_joint_rows(pins,concat(integral,vector(6)))]))
};

fc_valid(bounds, anchor) = {
  for(i=1,matsize(bounds)[1],
    my(w = bounds[i,1]);
    if(w[1]<0 || w[2]<0 || bounds[i,2]+w*anchor<0,
      return(0))
  );
  1
};

\\ Once all chart columns have nonnegative slopes and are integral at
\\ the corner, their reductions are constant on each of the four faces.
fc_baseline(weights, sample_point, anchor) = {
  local(chart_prime=3, sample=sample_point, slot_weights=weights);
  my(full = chart_basis([1..10]), R = full[2], W = full[3], delta = anchor-sample);
  if(#R!=42,error("unexpected ambient rank"));
  my(M = vector(4,i,matrix(42,2730)), current = 0, checks = 0);
  my(offsets = [[0,0,0]~,[0,1,0]~,[1,0,0]~,[1,1,0]~]);
  for(i=1,42,
    checks++;
    if(!fc_valid(chart_bounds(full[1],R,W,i),anchor),error("ambient chart unstable"))
  );
  for(r=1,2, forsubset([10,2*r],subset,
    my(Q = Vec(subset), T = setminus([1..10],Q));
    my(A = chart_basis(Q), B = chart_basis(T), X = sp_project(Q), Y = sp_project(T));
    for(i=1,#A[2],
      checks++;
      if(!fc_valid(chart_bounds(A[1],A[2],A[3],i),anchor),error("left factor unstable",Q))
    );
    for(j=1,#B[2],
      checks++;
      if(!fc_valid(chart_bounds(B[1],B[2],B[3],j),anchor),error("right factor unstable",T))
    );
    for(i=1,#A[2], for(j=1,#B[2],
      my(pivot = A[3][A[2][i]]+B[3][B[2][j]]);
      current++;
      for(k=1,42,
        my(c = A[1][X[R[k]],i]*B[1][Y[R[k]],j]);
        if(c,
          my(w = W[R[k]]-pivot);
          for(a=1,4, M[a][k,current]=c*3^(w*(delta+offsets[a])))
        )
      )
    ))
  ));
  if(current!=2730,error("incomplete proper products"));
  my(C = chart_association(fc_quartic()));
  for(i=1,#C,C[i]*=3^(W[i]*sample));
  C/=content(C);
  my(pivot=1);
  while(C[pivot]%3==0,pivot++);
  checks++;
  if(!fc_valid(chart_bounds(Mat(C),[pivot],W,1),anchor),error("quartic chart unstable"));
  my(ranks = vector(4,a,
    my(Q = vector(42,k,C[R[k]]*3^((W[R[k]]-W[pivot])*(delta+offsets[a])))~);
    [matrank(Mod(M[a],3)),matrank(Mod(matconcat([M[a],Q]),3))]));
  print(["baseline strip",anchor[3],"chart columns",checks,"proper columns",current,
    "faces (proper, plus quartic)",ranks]);
  ranks
};

fc_run() = {
  local(test_slopes=[0,1,2,3,4,5,12,7,8,9]);
  my(weights = vector(10,i,if(i<=6,[1,1,(i-1)%3],[1,0,0])));
  my(specimens = [[[3,30,0],[3,5,0],[1,1,0]],[[3,30,1],[3,5,1],[1,1,0]],
    [[3,30,2],[3,5,2],[1,1,0]],[[10,15,10],[3,5,3],[1,1,1]]]);
  my(expected = [[1,4,6],[1,4,7],[1],[1]]);
  print(["input",3,test_slopes,"depth weights",weights]);
  for(j=1,#specimens,
    my(sample = specimens[j][1]~, anchor = specimens[j][2]~, varies = specimens[j][3]);
    my(specs = if(j<=2,fc_fibre(weights,sample),[fc_quartic()]));
    my(A = chart_minor(3,weights,sample,specs));
    if(!chart_face(A,sample,anchor,varies) || A[2]!=expected[j],
      error("depth face failed",j,A[1]));
    print(["generation",anchor,varies,"sample",sample,"rank",A[1],"association columns",A[2],
      "condensed inequalities",matsize(A[5])[1],"net weight",A[4]]);
  );
  for(h=0,1,
    if(fc_baseline(weights,[3,30,h]~,[3,5,h]~)!=vector(4,i,[39,40]),
      error("unexpected baseline face ranks",h))
  );
};

iferr(fc_run(),err,print(err);quit(1));
quit;
