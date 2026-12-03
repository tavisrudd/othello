\\ Every matrix entry is a rational coefficient times p^(row weight-column weight).
\\ A weight [x,y] denotes x*b+y*g, with pin depth b+g and free depth b.

sp_matchings(slots) = {
  if(!#slots, return([[]]));
  my(out = List());
  forstep(i = 2, #slots, 2,
    my(inside = if(i > 2, slots[2..i-1], []));
    my(outside = if(i < #slots, slots[i+1..#slots], []));
    foreach(sp_matchings(inside), left,
      foreach(sp_matchings(outside), right,
        listput(out, concat([[[slots[1], slots[i]]], left, right]))
      )
    )
  );
  Vec(out)
};

sp_local(slots) = {
  my(matchings = sp_matchings([1 .. #slots]));
  matrix(2^#slots, #matchings, i, j,
    prod(k = 1, #matchings[j],
      my(edge = matchings[j][k]);
      my(a = edge[1], b = edge[2]);
      my(x = bittest(i-1, a-1), y = bittest(i-1, b-1));
      if(x, if(y, 0, -1), if(y, 1, slots[b]-slots[a]))
    )
  )
};

sp_weights(slots) = {
  vector(2^#slots, i,
    [sum(j = 1, #slots, bittest(i-1, j-1)),
     sum(j = 1, #slots, (slots[j] <= 6)*bittest(i-1, j-1))]
  )
};

sp_project(slots) = {
  vector(1024, i, 1 + sum(j = 1, #slots, bittest(i-1, slots[j]-1)*2^(j-1)))
};

\\ Keep the smallest constant at each slope. All discarded inequalities
\\ with that slope follow from the retained one.
sp_require(slope, constant) = {
  my(old);
  if(!mapisdefined(sp_inequalities, slope, &old) || constant < old,
    mapput(sp_inequalities, slope, constant)
  )
};

sp_eliminate(M, row_weights, col_weights, rank, region) = {
  my(p = region[1], sample = [region[2],region[3]]~, varying = region[4..5]);
  my(rows = [1 .. matsize(M)[1]], cols = [1 .. matsize(M)[2]]);
  my(out = List(), selected = List(), comparisons = 0);
  for(k = 1, rank,
    my(n = matsize(M)[1], m = matsize(M)[2]);
    my(valuations = matrix(n,m,i,j, if(M[i,j], valuation(M[i,j],p),0)));
    my(best = [], ri = 0, cj = 0);
    for(j = 1, m, for(i = 1, n, if(M[i,j],
      my(weight = row_weights[i]-col_weights[j]);
      my(height = max(abs(numerator(M[i,j])),denominator(M[i,j])));
      my(key = [valuations[i,j]+weight*sample, varying[1]*weight[1],
                varying[2]*weight[2], height]);
      if(!ri || lex(key,best)<0, best=key; ri=i; cj=j)
    )));
    if(!ri, error("rank below expected rank"));
    my(weight = row_weights[ri]-col_weights[cj], val = valuations[ri,cj]);
    for(j = 1, m, for(i = 1, n, if(M[i,j],
      sp_require(row_weights[i]-col_weights[j]-weight,
        valuations[i,j]-val);
      comparisons++
    )));
    listput(out, [val, weight[1], weight[2]]);
    listput(selected, [rows[ri],cols[cj]]);
    my(R = setminus([1..n],[ri]), C = setminus([1..m],[cj]));
    M = vecextract(M,R,C) - vecextract(M,R,[cj])*vecextract(M,[ri],C)/M[ri,cj];
    rows = vecextract(rows,R); cols = vecextract(cols,C);
    row_weights = vecextract(row_weights,R); col_weights = vecextract(col_weights,C)
  );
  if(M != 0, error("rank exceeds expected rank"));
  [Vec(out), Vec(selected), comparisons]
};

sp_saturate(M, weights, region) = {
  my(rank = matsize(M)[2], p = region[1]);
  my(steps = sp_eliminate(M, weights, vector(rank,j,[0,0]), rank, region));
  my(selected = apply(step->step[1], steps[2]));
  my(basis_weights = apply(i->weights[i],selected));
  my(basis = M * vecextract(M,selected,[1..rank])^(-1));
  if(vecextract(basis,selected,[1..rank]) != matid(rank), error("invalid selected rows"));
  my(checks = steps[3]);
  for(i = 1, #weights, for(j = 1, rank, if(basis[i,j],
    sp_require(weights[i]-basis_weights[j], valuation(basis[i,j],p));
    checks++
  )));
  [basis, basis_weights, steps[2], checks]
};

sp_zipped_columns(first, second, a, b) = {
  my(q = sp_project(a), t = sp_project(b));
  vector(#second[2], j, vector(1024,i,first[1][q[i],1]*second[1][t[i],j])~)
};

sp_pinned_determinant() = {
  Mat(vector(64,i,
    matdet(matrix(6,6,h,j,
      my(t = j-1, y = bittest(i-1,j-1));
      t^((h-1)%3) * if(h<=3,1-y,if(y,1,t))
    ))
  )~)
};

sp_products(region, extra) = {
  my(columns = List(), weights = List(), pivots = List(), checks = 0);
  forsubset([6,4], quartet,
    my(sextet = setminus([1..10],Vec(quartet)));
    my(A = sp_local(quartet), B = sp_local(sextet));
    my(relation = A*[A[1,2],-A[1,1]]~);
    my(first = sp_saturate(Mat(relation),sp_weights(quartet),region));
    my(second = sp_saturate(B,sp_weights(sextet),region));
    listput(pivots,[Vec(quartet),first[3],second[3]]);
    checks += first[4] + second[4];
    my(block = sp_zipped_columns(first,second,quartet,sextet));
    for(j = 1, #block,
      listput(columns, block[j]);
      listput(weights, first[2][1]+second[2][j])
    )
  );
  if(extra,
    my(pins = [1..6], frees = [7..10]);
    my(first = sp_saturate(sp_pinned_determinant(),sp_weights(pins),region));
    my(second = sp_saturate(sp_local(frees),sp_weights(frees),region));
    listput(pivots,[pins,first[3],second[3]]);
    checks += first[4] + second[4];
    my(block = sp_zipped_columns(first,second,pins,frees));
    for(j = 1, #block,
      listput(columns, block[j]);
      listput(weights, first[2][1]+second[2][j])
    )
  );
  [matconcat(Vec(columns)),Vec(weights),Vec(pivots),checks]
};

sp_run(region, {extra = 0}) = {
  local(sp_inequalities = Map());
  my(products = sp_products(region,extra));
  my(steps = sp_eliminate(products[1],sp_weights([1..10]),products[2],26,region));
  my(bounds = Mat(sp_inequalities));
  my(sample = [region[2],region[3]]~, varying=region[4..5]);
  my(failed = List(), bound_records = List());
  for(i=1,matsize(bounds)[1],
    my(slope = bounds[i,1], constant = bounds[i,2]);
    listput(bound_records,[constant,slope[1],slope[2]]);
    if(slope*sample + constant < 0 || (varying[1] && slope[1]<0) || (varying[2] && slope[2]<0),
      listput(failed,[constant,slope[1],slope[2]])
    )
  );
  [region,steps[1],steps[2],products[3],products[4]+steps[3],Vec(bound_records),Vec(failed)]
};

\\ In the two constant-gap chambers, record the valuation after substituting
\\ that gap. All six chambers allow the free depth to increase.
sp_fixed_gap(value, gap) = {
  if(gap < 2, [value[1]+gap*value[3],value[2],0],value)
};

sp_certificate() = {
  print("{\"rays\": [0,1,2,3,4,5,6,7,8,9], \"pins\": [0,1,2,3,4,5],");
  print("\"region_format\": [\"prime\",\"minimum_free_depth\",\"minimum_gap\",\"free_depth_unbounded\",\"gap_unbounded\"],");
  print("\"valuation_format\": [\"constant\",\"free_depth_coefficient\",\"gap_coefficient\"],");
  print("\"regions\": [");
  for(extra=0,1,for(p=2,3,for(g=0,2,
    my(result = sp_run([p,2,g,1,g==2],extra));
    if(#result[7], error("pivot verification failed on region ",result[1]));
    my(values = apply(v->sp_fixed_gap(v,g),result[2]));
    my(suffix = select(v->v!=[0,0,0],values));
    my(expected = if(g==0,[],if(g==1,vector(3,j,[1,0,0]),
      [[1,0,0],[1,0,0],[-1,0,1],[0,0,1]])));
    if(extra && g>0, expected = vector(2,j,[1,0,0]));
    if(suffix!=expected, error("unexpected Smith valuations on region ",[extra,result[1]]));
    print("  {\"extra_determinant\": ",extra,", \"region\": ",result[1],", \"smith_nonzero\": ",suffix,
      ", \"final_pivots\": ",result[3],", \"comparisons\": ",result[5],",");
    print("   \"local_pivots\": ",result[4],",");
    print("   \"pivot_and_basis_bounds\": ",result[6],"}",if(extra && p==3 && g==2,"",","))
  )));
  print("]}");
};
