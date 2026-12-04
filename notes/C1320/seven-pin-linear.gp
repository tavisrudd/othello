read("notes/C1320/ternary-decet-words.gp");

pl_rows(pins, slopes, coords) = {
  my(free = setminus([1..10],pins));
  vector(10,i,
    my(t = slopes[i], j = setsearch(free,i));
    if(!j,[1,t,t^2,t^3,0],j==3,[0,0,0,0,1],
      concat(vector(4,h,coords[4*(j-1)+h]),[1])))
};

pl_certificate(pins, slopes, depths, R, reconstruct, dual) = {
  my(C = matrix(#R,8));
  for(j=1,8,C[,j] = mp_det(pl_rows(pins,slopes,matid(8)[,j]),R,slopes,depths));
  if(matrank(C)!=8,error("unexpected rational rank",pins));
  my(T = (mathnf(C~)~)^-1, S = C*T);
  if(denominator(S)!=1 || matrank(Mod(S,3))!=8,error("saturation failed"));
  my(res = dual*Mod(S,3), rank = matrank(res));
  if(rank==2,
    my(pivots = Vec(matindexrank(res)[2]), residues = List());
    foreach(pivots,j,
      my(v = T[,j]/content(T[,j]), rows = pl_rows(pins,slopes,v));
      my(words = mp_det(rows,[1..1024],slopes,depths), restricted = C*v);
      if(words!=reconstruct*restricted || content(words)==0,error("linear identity failed"));
      my(prim = Mod(vecextract(words/content(words),R),3));
      listput(residues,dual*prim);
      print(["full-word witness",pins,Vec(v),valuation(content(words),3),lift(dual*prim)])
    );
    if(matrank(matconcat(Vec(residues)))!=2,error("actual rows miss quotient"))
  );
  rank
};

pl_run() = {
  my(t = [0,1,2,3,4,5,12,7,8,9], d = [8,9,10,8,9,10,3,3,3,3]);
  my(H = mp_basis([1..10],t,d), R = Vec(matindexrank(Mod(H,3))[1]));
  my(reconstruct = H*vecextract(H,R,[1..42])^-1);
  if(denominator(reconstruct)%3==0,error("invalid word chart"));
  my(P = mp_proper(R,t,d), V = mp_det(mp_rows(t,[],[],[]),R,t,d));
  my(base = matconcat([P,Mod(V/content(V),3)]), dual = matker(base~)~);
  if([matrank(P),matrank(base)]!=[39,40],error("unexpected base"));
  my(hist = [0,0,0], winners = List(), deep = List());
  forsubset([10,7],subset,
    my(pins=Vec(subset),r=pl_certificate(pins,t,d,R,reconstruct,dual));
    hist[r+1]++;
    if(r==2,listput(winners,pins));
    if(setminus([1..6],pins)==[],listput(deep,r))
  );
  if(hist!=[104,14,2] || Vec(deep)!=[1,0,0,1] ||
     Vec(winners)!=[[1,2,3,5,6,7,10],[2,3,4,5,6,7,10]],error("changed classification"));
  print(["ranks",matrank(P),matrank(base),"all pin sets",hist,"deep six",Vec(deep)])
};
iferr(pl_run(),err,print(err);quit(1));
quit;
