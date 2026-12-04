read("notes/C1320/ternary-decet-words.gp");

sg_coefficients(pins, slopes, depths, words) = {
  my(free = setminus([1..10],pins));
  matconcat(vector(8,k,
    my(active = free[1+(k>4)], component = 1+(k-1)%4);
    my(M = vector(10,i,
      my(t = slopes[i]);
      if(setsearch(pins,i), [1,t,t^2,t^3,0],
        concat(vector(4,j,i==active && j==component),[1]))));
    mp_det(M,words,slopes,depths)
  ))
};

sg_saturate(A, expected) = {
  if(matrank(A)!=expected,error("unexpected coefficient rank"));
  my(H = A*(mathnf(A~)~)^(-1));
  if(denominator(H)!=1 || matrank(Mod(H,3))!=expected,error("invalid saturation"));
  H
};

sg_types(A) = {
  if(denominator(A)!=1,error("sublattice coordinates are not integral"));
  my(smith = matsnf(A));
  if(#smith!=8 || vecprod(smith)==0,error("expected a finite quotient"));
  my(exponents = vecsort(select(v->v>0,apply(d->valuation(d,3),smith))));
  if(vecsum(exponents)!=valuation(matdet(mathnf(A)),3),
    error("Smith order disagrees with the Hermite index"));
  exponents
};

sg_depths(S, B, A, image) = {
  my(indices = Vec(matindexrank(image)[2]), cut = [1..8]);
  my(C = vecextract(A,cut,cut), depths = List());
  foreach(indices, j,
    my(unit = matid(8)[,j], coeffs = C^-1*unit);
    my(depth = valuation(denominator(coeffs),3), lift = 3^depth*coeffs);
    if(denominator(lift)%3==0 || vecextract(B,[1..42],cut)*lift != 3^depth*S[,j],
      error("saturation class failed to lift to a congruence"));
    listput(depths,depth)
  );
  Vec(depths)
};

sg_run() = {
  my(slopes = [0,1,2,3,4,5,12,7,8,9], depths = [8,9,10,8,9,10,3,3,3,3]);
  my(H = mp_basis([1..10],slopes,depths), words = Vec(matindexrank(Mod(H,3))[1]));
  if(#words!=42,error("unexpected ambient rank"));
  if(denominator(H*vecextract(H,words,[1..42])^-1)%3==0,error("invalid word chart"));
  my(P = mp_proper(words,slopes,depths), dual = matker(P~)~);
  my(Q = mp_det(mp_rows(slopes,[],[],[]),words,slopes,depths));
  my(base = matconcat([P,Mod(Q/content(Q),3)]), residual = matker(base~)~);
  if([matrank(P),matrank(base)]!=[39,40],error("unexpected base ranks"));
  my(hist = vector(3,i,Map()), winners = List(), profile = vector(3));
  forsubset([10,7], subset,
    my(pins = Vec(subset), C = sg_coefficients(pins,slopes,depths,words));
    my(X = vecextract(C,[1..42],[1..4]), Y = vecextract(C,[1..42],[5..8]));
    my(S = sg_saturate(C,8), T = Vec(matindexrank(Mod(S,3))[1]));
    my(B = matconcat([sg_saturate(X,4),sg_saturate(Y,4),sg_saturate(X+Y,4)]));
    if(dual*Mod(B,3)!=0,error("individual blocks miss the proper span",pins));
    my(A = vecextract(S,T,[1..8])^-1*vecextract(B,T,[1..12]));
    if(S*A!=B,error("sublattice reconstruction failed"));
    my(exponents = sg_types(vecextract(A,[1..8],[1..8])), glued = sg_types(A));
    my(image = residual*Mod(S,3), rank = matrank(image));
    my(key = [exponents,glued], count = 0);
    mapisdefined(hist[rank+1],key,&count);
    mapput(hist[rank+1],key,count+1);
    profile[rank+1]++;
    if(rank==2,
      my(congruence = sg_depths(S,B,A,image));
      if(key!=[[3,3,3],[3,3]] || congruence!=[3,3],error("winner changed"));
      listput(winners,[pins,key,congruence])
    )
  );
  if(profile!=[104,14,2],error("unexpected rank counts",profile));
  print(["input",3,slopes,depths,"base ranks",[matrank(P),matrank(base)]]);
  for(r=0,2,print(["gain",r,"counts",profile[r+1],"Smith types",Mat(hist[r+1])]));
  foreach(winners,W,print(["winner",W]));
};

iferr(sg_run(),err,print(err);quit(1));
quit;
