\\ Certificates on the two depth chambers of the ten consecutive rays.
read("notes/C1320/six-pin-small-prime-chambers.gp");

chart_weights(slots) = apply(w -> if(last_four_deeper, [w[1],w[1]-w[2]],w), sp_weights(slots));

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

chart_association(parameters) = {
  my(rows = vector(10,i,
    my(t = i-1);
    if(!#parameters, vector(5,j,t^(j-1)),
      if(i<=6, [1,t,t^2,t^3,0],
        my(s = parameters[i-6], a = t*s+1, b = t*a+1);
        [s,a,b,t*b,1]))));
  vector(1024,i,matdet(matrix(10,10,h,j,
    my(second = bittest(i-1,j-1));
    rows[j][(h-1)%5+1] * if(h<=5,1-second,if(second,1,j-1))
  )))~
};

chart_check(p, reverse) = {
  local(chart_prime = p, last_four_deeper = reverse, sample = [6,12]~);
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
  my(proper_count = #columns);
  foreach([[-1,-1,-1,-1],[0,-1,-1,-1],[]], parameters,
    my(C = chart_association(parameters));
    for(i = 1, #C, C[i] *= chart_prime^(W[i]*sample));
    C /= content(C);
    my(row = 1); while(C[row]%chart_prime==0, row++);
    listput(columns,vecextract(C,R));
    listput(info,[W[row],chart_bounds(Mat(C),[row],W,1)])
  );
  my(M = Mod(matconcat(Vec(columns)),chart_prime), J = Vec(matindexrank(M)[2]));
  if(#J!=42 || matdet(vecextract(M,[1..42],J))==0, error("singular certificate"));
  my(net = [0,0], associations = List(), inequalities = 0);
  foreach(R, i, net += W[i]);
  foreach(J, j,
    my(record = info[j]); net -= record[1];
    if(j>proper_count, listput(associations,j-proper_count));
    for(k = 2, #record, for(i = 1, matsize(record[k])[1],
      my(slope = record[k][i,1], c = record[k][i,2]);
      if(vecmin(slope)<0 || c+slope*[1,1]~<0, error("column fails on the quadrant"));
      inequalities++
    ))
  );
  if(net!=[0,0], error("minor valuation changes with depth"));
  print([chart_prime,if(reverse,4,6),#J,Vec(associations),inequalities,net])
};

iferr(foreach([3,5,7],p,for(reverse=0,1,chart_check(p,reverse))), err, print(err);quit(1));
quit;
