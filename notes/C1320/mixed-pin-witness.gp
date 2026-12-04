read("notes/C1320/six-pin-small-prime-chambers.gp");

mp_basis(slots, slopes, depths) = {
  my(A = sp_local(vecextract(slopes, slots)));
  for(i = 1, matsize(A)[1],
    A[i,] *= 3^sum(j = 1, #slots, depths[slots[j]]*bittest(i-1,j-1)));
  my(H = A*(mathnf(A~)~)^(-1));
  if(matrank(Mod(H,3)) != matsize(A)[2], error("nonsaturated matching basis", slots));
  H
};

mp_proper(R, slopes, depths) = {
  my(columns = List());
  for(r = 1, 2, forsubset([10,2*r], subset,
    my(Q = Vec(subset), T = setminus([1..10],Q));
    my(A = mp_basis(Q,slopes,depths), B = mp_basis(T,slopes,depths));
    my(qr = sp_project(Q), tr = sp_project(T));
    for(i = 1, matsize(A)[2], for(j = 1, matsize(B)[2],
      listput(columns, vector(#R,k,A[qr[R[k]],i]*B[tr[R[k]],j])~)
    ))
  ));
  Mod(matconcat(Vec(columns)),3)
};

mp_rows(slopes, pins, parameters, offsets) = {
  my(free = setminus([1..10],pins));
  vector(10,i,
    my(t = slopes[i], f = setsearch(free,i));
    if(!#pins, [1,t,t^2,t^3,t^4], !f, [1,t,t^2,t^3,0],
      my(s = parameters[f], a = t*s+offsets[1], b = t*a+offsets[2]);
      [s,a,b,t*b,1]))
};

mp_det(M, R, slopes, depths) = {
  vector(#R,k,
    matdet(matrix(10,10,h,j,
      my(second = bittest(R[k]-1,j-1));
      M[j][(h-1)%5+1]*if(h<=5,1-second,if(second,3^depths[j],slopes[j]))
    )))~
};

mp_witness(spec, slopes, depths, R, reconstructed) = {
  my(M = mp_rows(slopes,spec[1],spec[2],spec[3]));
  my(C = mp_det(M,[1..1024],slopes,depths));
  my(V = vecextract(C,R), gcd = content(C), val = valuation(gcd,3));
  if(!gcd || reconstructed*V != C || valuation(content(V),3) != val,
    error("full word reconstruction or content disagrees"));
  my(primitive = C/gcd, support = List());
  for(i = 1, #primitive,
    if(primitive[i]%3, listput(support,[i,primitive[i]%3])));
  [val, Mod(vecextract(primitive,R),3), Vec(support)]
};

mp_families(deep) = {
  my(shallow = setminus([1..10],deep), families = List([deep]));
  foreach(deep, i, foreach(shallow, j,
    listput(families, setunion(setminus(deep,[i]),[j]))));
  foreach(deep, i, listput(families,setminus(deep,[i])));
  Vec(families)
};

mp_grid(pins, slopes, depths, R, functional) = {
  my(columns = List(), count = 0, zeros = 0);
  foreach([[1,1],[1,0],[1,-1],[0,1]], offsets,
    forvec(s = vector(10-#pins,i,[-1,0]),
      my(C = mp_det(mp_rows(slopes,pins,Vec(s),offsets),R,slopes,depths));
      count++;
      if(C == 0, zeros++; next);
      my(primitive = C/3^valuation(content(C),3));
      listput(columns, functional*Mod(primitive,3))
    ));
  [count, zeros, if(#columns,matrank(matconcat(Vec(columns))),0)]
};

\\ Each of the three free rows is affine in its own parameter and both
\\ offsets. The tensor is multiaffine in the parameters and has degree
\\ at most three in each offset. Rational interpolation gives its span.
mp_seven_pin_span(pins, slopes, depths, R, functional) = {
  my(columns = List());
  forvec(offsets = [[0,3],[0,3]],
    forvec(s = vector(3,i,[-1,0]),
      listput(columns,mp_det(mp_rows(slopes,pins,Vec(s),Vec(offsets)),R,slopes,depths))
    ));
  my(A = matconcat(Vec(columns)));
  A = vecextract(A,[1..42],Vec(matindexrank(A)[2]));
  my(H = A*(mathnf(A~)~)^(-1));
  if(matrank(Mod(H,3)) != matsize(H)[2],error("nonsaturated family basis"));
  [matsize(H)[2],matrank(functional*Mod(H,3))]
};

mp_run() = {
  my(slopes = [0,1,2,3,4,5,12,7,8,9], depths = [8,9,10,8,9,10,3,3,3,3]);
  my(H = mp_basis([1..10],slopes,depths), R = Vec(matindexrank(Mod(H,3))[1]));
  if(#R != 42,error("unexpected Hodge rank"));
  my(reconstructed = H*vecextract(H,R,[1..42])^-1);
  if(denominator(reconstructed)%3 == 0,error("word chart must be locally integral"));
  my(P = mp_proper(R,slopes,depths));
  my(deep = [1..6], specs = [[[],[],[]],
    [deep,[-1,0,0,-1],[0,1]], [deep,[-1,0,0,0],[0,1]]]);
  my(ranks = List([matrank(P)]), base, values = List());
  foreach(specs, spec,
    my(W = mp_witness(spec,slopes,depths,R,reconstructed));
    P = matconcat([P,W[2]]);
    listput(ranks,matrank(P)); listput(values,[spec,W[1],W[3]]);
    if(!#spec[1],base=P)
  );
  if(Vec(ranks) != [39,40,41,42],error("unexpected completion ranks",Vec(ranks)));
  print(["input",3,slopes,depths,"ranks",Vec(ranks)]);
  foreach(values,W,print(["witness",W]));
  my(seven_pin_pair = [[1..7],[1,2,3,4,5,6,10]], mixed = base);
  foreach(seven_pin_pair, pins,
    my(spec = [pins,[-1,-1,-1],[1,1]]);
    my(W = mp_witness(spec,slopes,depths,R,reconstructed));
    if(W[1] != 17 || matrank(matconcat([base,W[2]])) != 41,
      error("unexpected seven-pin witness"));
    mixed = matconcat([mixed,W[2]]);
    print(["mixed witness",spec,W[1],W[3],matrank(mixed)])
  );
  if(matrank(mixed) != 42,error("mixed certificate failed"));
  my(annihilator = matker(base~)~, observed = List());
  foreach(mp_families(deep), pins,
    listput(observed,mp_grid(pins,slopes,depths,R,annihilator));
    print(["family",pins,observed[#observed]])
  );
  my(expected = concat([[2],vector(24,i,0),[1,0,0,1,0,0]]));
  if(apply(row->row[3],Vec(observed)) != expected,error("family rank changed"));
  my(histogram = vector(3), detecting = List());
  forsubset([10,7], subset,
    my(pins = Vec(subset), result = mp_grid(pins,slopes,depths,R,annihilator));
    histogram[result[3]+1]++;
    if(result[3],listput(detecting,pins))
  );
  if(histogram != [118,2,0] || Vec(detecting) != seven_pin_pair,
    error("unexpected seven-pin grid distribution",histogram,Vec(detecting)));
  print(["all seven-pin grids",histogram,Vec(detecting)]);
  my(seven = List());
  foreach(setminus([1..10],deep), i,
    my(pins = setunion(deep,[i]), result = mp_seven_pin_span(pins,slopes,depths,R,annihilator));
    listput(seven,result);
    print(["saturated seven-pin span",pins,result])
  );
  if(Vec(seven) != [[5,1],[5,0],[5,0],[5,1]],error("unrestricted seven-pin bound changed"));

};

iferr(mp_run(),err,print(err);quit(1));
quit;
