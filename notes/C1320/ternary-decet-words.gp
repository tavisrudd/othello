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
