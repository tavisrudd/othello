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
  [#J,#K,J,vecextract(change,[1..#J],K),change]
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

\\ Each column fixes the only free row contributing to W. Its W-minor
\\ is unchanged by every quotient perturbation. Include the full depth
\\ weight of each tested word before taking a minimum over the chart.
fp_fixed_factors(pins, slopes, depths, words) = {
  my(free = setminus([1..10],pins));
  vector(9,j,
    my(active = free[1+(j-1)\3], component = 1+(j-1)%3);
    my(W = setunion(pins,[active]));
    my(M = vector(6,k,my(t=slopes[W[k]]);
      if(W[k]==active,vector(3,h,h==component),[1,t,t^2])));
    my(gain = +oo);
    foreach(words,word,
      my(tests = vector(6,k,if(bittest(word-1,W[k]-1),[0,1],[1,slopes[W[k]]])));
      my(det = matdet(matrix(6,6,k,l,M[k][1+(l-1)%3]*tests[k][1+(l>3)])));
      if(det,
        my(weight = sum(i=1,10,depths[i]*bittest(word-1,i-1)));
        gain = min(gain,weight+valuation(det,3))
      )
    );
    if(gain==+oo,error("zero fixed factor in a full rank fibre"));
    gain
  )
};

fp_precision(pins, slopes, depths, projection, words, change) = {
  my(free = setminus([1..10],pins));
  my(gauge = valuation(matdet(Mat([projection[free[4]]~,projection[free[5]]~])),3));
  my(fixed = fp_fixed_factors(pins,slopes,depths,words));
  my(loss = vector(9,j,valuation(denominator(change[j,]),3)));
  my(raw = vecmax(loss), reduced = max(gauge,vecmax(loss-fixed)));
  [raw,gauge+1,1+max(gauge,raw),reduced+1]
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
    my(precision = vector(4), needed = vector(3));
    forsubset([10,5], subset,
      my(pins = Vec(subset), fibre = fp_fibre(pins,slopes,depths,projection,words,residual));
      if(fibre[1]!=9,error("unexpected rational fibre rank",power,pins));
      my(bound = fp_precision(pins,slopes,depths,projection,words,fibre[5]));
      for(i=1,#bound,precision[i]=max(precision[i],bound[i]));
      needed[fibre[2]+1] = max(needed[fibre[2]+1],bound[4]);
      histogram[fibre[2]+1]++;
      if(fibre[2]==2,listput(complete,pins));
      if(fibre[2]>best,best=fibre[2];winner=pins;record=fibre)
    );
    if(histogram != if(power==1,[220,28,4],[252,0,0]),error("unexpected rank distribution"));
    print(["quotient power",power,"residual rank counts",histogram,"complete pin sets",Vec(complete)]);
    if(precision != if(power==1,[24,3,25,19],[19,4,20,15]) ||
      needed != if(power==1,[19,19,16],[15,0,0]),error("unexpected precision bound"));
    print(["Smith exponent, gauge digits, raw digits, refined digits",precision,
      "refined digits by rank",needed]);
    if(best, print(["winner",winner,"ranks",record[1..2],
      "witnesses",fp_verify(winner,slopes,depths,projection,words,reconstructed,base,record)]))
  )
};

iferr(fp_run(),err,print(err);quit(1));
quit;
