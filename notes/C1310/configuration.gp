\\ Run from the Othello root with gp -fq notes/C1310/configuration.gp.
\\ Five finite vertices lie on Z/5 and the sixth vertex is infinity.
colour(i,j) = if(j == 6, i, 1 + ((3*(i+j-2)) % 5));
fail(message) = { print(message); quit(1); };
edges = concat(vector(5,i,vector(6-i,j,[i,i+j])));
inc = matrix(15,6,i,j, (edges[i][1]==j) + (edges[i][2]==j));
match = matrix(15,5,i,j, colour(edges[i][1],edges[i][2])==j);
ones = matrix(15,15,i,j,1);
gram = 2*ones - 2*matid(15) - inc*inc~ - 2*match*match~;
\\ Keep fourteen curves and replace the last with the incidence class.
change = matid(15);
change[,15] = vector(15,i,1/6)~;
sat = change~ * gram * change;
if(denominator(sat)!=1,fail("Nonintegral incidence lattice"));
smith = vecsort(matsnf(sat));
expected = [1,1,1,1,1,2,2,4,4,4,4,24,24,24,24];
if(smith!=expected,fail("Smith factors differ"));
if(charpoly(gram)!=(x-12)*(x+8)^4*(x+6)^5*(x+2)^5,fail("Spectrum differs"));
axisprojector = inc*inc~/4 - ones/6;
if(axisprojector^2!=axisprojector || gram*axisprojector!=-6*axisprojector,fail("Axis eigenspace differs"));

\\ Independent local index from the actual integral conditions on 14 lifts.
\\ Coordinates omit the sixth axis. The four columns are e_i - e_6.
heart = matrix(5,4,i,j,1+(i==j));
scalar = [1,1,1,0;0,0,1,1;1,0,1,1;1,1,0,0];
if(lift(Mod(scalar^2+scalar+matid(4),2))!=0*scalar,fail("Invalid heart operator"));

local_index(p) = {
  my(slope = if(p==2,scalar,0*scalar));
  my(lifts = matconcat([p*matid(10),matconcat([heart;heart*slope])]));
  my(positions = concat(vector(5,i,vector(6-i,j,[i,i+j-1]))));
  my(pairs = concat(vector(13,i,vector(14-i,j,[i,i+j]))));
  my(constraints = matrix(#pairs,#positions));
  for(k=1,#positions,
    my(i=positions[k][1],j=positions[k][2],b=matrix(5,5));
    b[i,j]=1; b[j,i]=1;
    my(alt=matconcat([0*b,b;-b,0*b]));
    my(values=lifts~*alt*lifts);
    for(a=1,#pairs,constraints[a,k]=values[pairs[a][1],pairs[a][2]]);
  );
  my(factors=matsnf(constraints));
  return(prod(i=1,#factors,p^2/gcd(p^2,factors[i])));
};

idx2=local_index(2);
idx3=local_index(3);
if(idx2!=2^18 || idx3!=3^14,fail("Local gluing index differs"));
if(matdet(sat)!=2^12*(idx2*idx3)^2/(4*6^24),fail("Discriminant mismatch"));
print("{\"smith\":",smith,",\"curve_discriminant\":",matdet(gram),",\"ns_discriminant\":",matdet(sat),",\"divisor_form_index_at_2\":",idx2,",\"divisor_form_index_at_3\":",idx3,"}");
quit;
