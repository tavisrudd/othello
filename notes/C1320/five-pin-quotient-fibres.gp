read("notes/C1320/ternary-decet-words.gp");

fp_rows(pins, slopes, projection, parameters) = {
  my(free = setminus([1..10],pins));
  vector(10,i,
    my(t = slopes[i], j = setsearch(free,i));
    if(j, concat(parameters[3*j-2..3*j],projection[i]), [1,t,t^2,0,0])
  )
};

fp_columns(pins, slopes, depths, projection, words) = {
  my(free = setminus([1..10],pins));
  if(matdet(Mat([projection[free[4]]~,projection[free[5]]~])) == 0,
    error("chosen gauge rows need independent quotient projections"));
  matconcat(vector(9,j,
    my(parameters = vector(15,k,k==j));
    mp_det(fp_rows(pins,slopes,projection,parameters),words,slopes,depths)
  ))
};

fp_fibre(pins, slopes, depths, projection, words, residual) = {
  my(A = fp_columns(pins,slopes,depths,projection,words));
  my(J = Vec(matindexrank(A)[2]));
  if(!#J,return([0,0,[],[]]));
  A = vecextract(A,[1..#words],J);
  my(change = (mathnf(A~)~)^(-1), H = A*change);
  if(matrank(Mod(H,3)) != #J,error("coefficient span failed to saturate"));
  my(K = Vec(matindexrank(residual*Mod(H,3))[2]));
  [#J,#K,J,vecextract(change,[1..#J],K)]
};

\\ Expand on the six W columns. Moving them before the four quotient
\\ columns has even sign. Each term assigns one free slot to W.
fp_split_words(M, pins, slopes, depths) = {
  my(free = setminus([1..10],pins));
  vector(1024,word,
    my(tests = vector(10,i,if(bittest(word-1,i-1),[0,3^depths[i]],[1,slopes[i]])));
    sum(j=1,#free,
      my(W = setunion(pins,[free[j]]), U = setminus(free,[free[j]]));
      my(left = matrix(6,6,i,k,M[W[i]][1+(k-1)%3]*tests[W[i]][1+(k>3)]));
      my(right = matrix(4,4,i,k,M[U[i]][4+(k-1)%2]*tests[U[i]][1+(k>2)]));
      (-1)^(vecsum(W)-21)*matdet(left)*matdet(right)
    )
  )~
};

fp_verify(pins, slopes, depths, projection, words, reconstructed, base, fibre) = {
  my(J = fibre[3], change = fibre[4]);
  my(current = base, witnesses = List());
  for(j=1,fibre[2],
    my(coefficients = change[,j], parameters = vector(15));
    coefficients *= denominator(coefficients);
    for(k=1,#J, parameters[J[k]] = coefficients[k]);
    my(M = fp_rows(pins,slopes,projection,parameters));
    my(C = mp_det(M,[1..1024],slopes,depths));
    if(C != fp_split_words(M,pins,slopes,depths),error("Laplace expansion disagrees"));
    my(gcd = content(C), V = vecextract(C,words));
    if(!gcd || C != reconstructed*V || valuation(content(V),3)!=valuation(gcd,3),
      error("full word reconstruction failed"));
    my(normalized = C/gcd, support = List());
    for(k=1,#normalized, if(normalized[k]%3,listput(support,[k,normalized[k]%3])));
    current = matconcat([current,Mod(vecextract(normalized,words),3)]);
    if(matrank(current)!=40+j,error("explicit five-pin class did not raise the rank"));
    listput(witnesses,[parameters,valuation(gcd,3),Vec(support)])
  );
  Vec(witnesses)
};

fp_run() = {
  my(slopes = [0,1,2,3,4,5,12,7,8,9], depths = [8,9,10,8,9,10,3,3,3,3]);
  my(H = mp_basis([1..10],slopes,depths), words = Vec(matindexrank(Mod(H,3))[1]));
  if(#words!=42,error("unexpected Hodge rank"));
  my(reconstructed = H*vecextract(H,words,[1..42])^(-1));
  if(denominator(reconstructed)%3==0,error("word chart must be locally integral"));
  my(P = mp_proper(words,slopes,depths));
  my(quartic = mp_det(mp_rows(slopes,[],[],[]),words,slopes,depths));
  my(base = matconcat([P,Mod(quartic/content(quartic),3)]));
  if(matrank(P)!=39 || matrank(base)!=40,error("unexpected proper-product ranks"));
  my(residual = matker(base~)~);
  print(["input",3,slopes,depths,"base ranks",[matrank(P),matrank(base)]]);
  for(power = 1, 2,
    my(projection = apply(t->[1,t^power],slopes));
    my(histogram = vector(3), best = -1, winner = [], record = [], complete = List());
    forsubset([10,5], subset,
      my(pins = Vec(subset), fibre = fp_fibre(pins,slopes,depths,projection,words,residual));
      if(fibre[1]!=9,error("unexpected rational fibre rank",power,pins));
      histogram[fibre[2]+1]++;
      if(fibre[2]==2,listput(complete,pins));
      if(fibre[2]>best,best=fibre[2];winner=pins;record=fibre)
    );
    if(histogram != if(power==1,[220,28,4],[252,0,0]),error("unexpected rank distribution"));
    print(["quotient power",power,"residual rank counts",histogram,"complete pin sets",Vec(complete)]);
    if(best, print(["winner",winner,"ranks",record[1..2],
      "witnesses",fp_verify(winner,slopes,depths,projection,words,reconstructed,base,record)]))
  )
};

iferr(fp_run(),err,print(err);quit(1));
quit;
