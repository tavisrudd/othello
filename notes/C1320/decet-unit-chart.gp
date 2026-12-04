read("notes/C1320/six-pin-small-prime-chambers.gp");

chart_weights(slots) = { vector(2^#slots,i,
  vector(#sample,k,sum(j=1,#slots,bittest(i-1,j-1)*slot_weights[slots[j]][k]))) };

chart_basis(slots) = {
  my(A = sp_local(slots), W = chart_weights(slots));
  for(i = 1, #W, A[i,] *= chart_prime^(W[i]*sample));
  my(H = A*(mathnf(A~)~)^-1);
  my(rows = Vec(matindexrank(Mod(H,chart_prime))[1]));
  [H*vecextract(H,rows,[1..#rows])^-1, rows, W]
};

\\ Retain the strongest intercept for each exponent pair of this column.
chart_bounds(H, rows, weights, j) = {
  my(bounds = Map(), pivot = weights[rows[j]]);
  for(i = 1, #weights, if(H[i,j],
    my(slope = weights[i]-pivot, c = valuation(H[i,j],chart_prime)-slope*sample, old);
    if(!mapisdefined(bounds,slope,&old) || c<old, mapput(bounds,slope,c))
  ));
  Mat(bounds)
};

chart_association(spec) = {
  my(pins=spec[1], parameters=spec[2], offsets=spec[3]);
  my(free=setminus([1..10],pins));
  my(rows = vector(10,i,
    my(t = i-1);
    if(!#parameters, vector(5,j,t^(j-1)),
      if(setsearch(pins,i), [1,t,t^2,t^3,0],
        my(s = parameters[setsearch(free,i)], a = t*s+offsets[1], b = t*a+offsets[2]);
        [s,a,b,t*b,1]))));
  vector(1024,i,matdet(matrix(10,10,h,j,
    my(second = bittest(i-1,j-1));
    rows[j][(h-1)%5+1] * if(h<=5,1-second,if(second,1,j-1))
  )))~
};

chart_minor(p, weights, sample_point, specs) = {
  local(chart_prime=p, sample=sample_point, slot_weights=weights);
  my(W = chart_weights([1..10]), R = chart_basis([1..10])[2]);
  if(#R!=42, error("unexpected Hodge rank"));
  my(columns = List(), info = List());
  for(r = 1, 2, forsubset([10,2*r], subset,
    my(Q = Vec(subset), T = setminus([1..10],Q));
    my(A = chart_basis(Q), B = chart_basis(T), X = sp_project(Q), Y = sp_project(T));
    my(left = vector(#A[2],i,chart_bounds(A[1],A[2],A[3],i)));
    my(right = vector(#B[2],j,chart_bounds(B[1],B[2],B[3],j)));
    for(i = 1, #left, for(j = 1, #right,
      listput(columns,vector(#R,k,A[1][X[R[k]],i]*B[1][Y[R[k]],j])~);
      listput(info,[A[3][A[2][i]]+B[3][B[2][j]],left[i],right[j]])
    ))
  ));
  my(proper_count = #columns,guards=List());
  foreach(specs, spec,
    my(C = chart_association(spec));
    for(i = 1, #C, C[i] *= chart_prime^(W[i]*sample));
    my(content_val=valuation(content(C),p));
    C /= content(C);
    my(row = 1); while(C[row]%chart_prime==0, row++);
    listput(columns,vecextract(C,R));
    \\ The graph rank bounds hold identically as the ten slopes vary.
    my(required=if(#spec[2],3,4), pin_min=if(#spec[2],#spec[1]-5,0));
    my(floor_w=vector(#sample,k,max(0,max(required-sum(i=1,10,1-weights[i][k]),
                       pin_min-sum(i=1,#spec[1],1-weights[spec[1][i]][k])))));
    listput(guards,[W[row],floor_w,content_val-W[row]*sample]);
    listput(info,[W[row],chart_bounds(Mat(C),[row],W,1)])
  );
  my(M = Mod(matconcat(Vec(columns)),chart_prime), J = Vec(matindexrank(M)[2]));
  if(#J!=42,return([#J]));
  if(matdet(vecextract(M,[1..42],J))==0,error("singular certificate"));
  my(net=vector(#sample), associations=List(), inequalities=0, bounds=Map());
  foreach(R, i, net += W[i]);
  foreach(J, j,
    my(record = info[j]); net -= record[1];
    if(j>proper_count, listput(associations,j-proper_count));
    for(k = 2, #record, for(i = 1, matsize(record[k])[1],
      my(slope = record[k][i,1], c = record[k][i,2]);
      my(old);
      if(!mapisdefined(bounds,slope,&old) || c<old,mapput(bounds,slope,c));
      inequalities++
    ))
  );
  [#J,Vec(associations),inequalities,net,Mat(bounds),apply(j->guards[j],Vec(associations))]
};

chart_face(result, sample, lower, varies) = {
  if(result[1]!=42,return(0));
  my(net=result[4],bounds=result[5]);
  if(net*(lower-sample),return(0));
  for(k=1,#varies,if(varies[k] && net[k],return(0)));
  for(i=1,matsize(bounds)[1],
    my(slope=bounds[i,1],constant=bounds[i,2]);
    if(slope*lower+constant<0,return(0));
    for(k=1,#varies,if(varies[k] && slope[k]<0,return(0)))
  );
  1
};

chart_slope_precision(result, lower, varies) = {
  my(precision=1);
  foreach(result[6],g,
    \\ The third field is the unscaled valuation of the pivot coefficient.
    my(loss=g[3]);
    for(k=1,#varies, if(varies[k] && g[1][k]>g[2][k],return(0));
      if(!varies[k],loss+=max(0,g[1][k]-g[2][k])*lower[k]));
    precision=max(precision,1+loss));
  precision
};

chart_cover(p,weights,sample,specs,corner) = {
  my(result=chart_minor(p,weights,sample,specs),n=#sample);
  if(!chart_face(result,sample,corner,vector(n,k,1)),error("chart does not cover the stated region"));
  my(bounds=result[5],needed=0);
  for(i=1,matsize(bounds)[1],my(s=vecsum(bounds[i,1]));if(s,needed=max(needed,ceil(-bounds[i,2]/s))));
  concat(result[1..4],[needed])
};
