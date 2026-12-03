\\ C1324 B1: exact check of [H_4:P_4] = prod_p p^(min_i rho_i(p)).
\\ rho_i(p) = distance in the Bruhat-Tits tree at p from [L_i] to the hull
\\ of the other three = min_{j<k; j,k != i} (d_ij + d_ik - d_jk)/2.
\\ Uses the Paper A library quartet-transfer.gp (library mode) for the
\\ matching-product columns; [H_4:P_4] is the product of the Smith factors
\\ of those columns in Z^16 (H_4 is saturated in Z^16).
\\ Replay (from this directory, PARI/GP 2.17.3):
\\   gp -q -s 2G quartet-index.gp </dev/null
\\ LIB must point to quartet-transfer.gp with
\\ sha256 1722f4e9a127f0c2a0367df6eee56d68f4dcc80602be3c9e0b99c8f0fae3faae.
transfer_library_only=1;
read("lib/quartet-transfer.gp");

vv(x,p)=if(x==0,10^9,valuation(x,p));
dist(A,B,p)={my(X=A^-1*B,m=10^9);
  for(r=1,2,for(c=1,2,m=min(m,vv(X[r,c],p))));
  vv(matdet(X),p)-2*m};
rho(Ls,p)={my(D=matrix(4,4,i,j,dist(Ls[i],Ls[j],p)));
  vector(4,i,my(o=setminus([1..4],[i]),m=10^9);
    for(a=1,3,for(b=a+1,3,m=min(m,(D[i,o[a]]+D[i,o[b]]-D[o[a],o[b]])/2)));m)};
index4(Ls)={my(s=smith_nonzero(matching_columns(Ls)));
  require(#s==2,"rank two");s[1]*s[2]};
predict(Ls)={my(N=abs(prod(i=1,4,matdet(Ls[i]))),f=factor(N)[,1],r=1);
  \\ primes not dividing any determinant: all four lattices equal the
  \\ standard one up to a unit, so rho=0 there.
  for(t=1,#f,r*=f[t]^vecmin(rho(Ls,f[t])));r};
check(Ls)={my(a=index4(Ls),b=predict(Ls));[a==b,a];};

\\ Named examples.
run_named()={
  my(binary=[[2,0;0,1],[1,0;1,2],[1,0;0,4],[1,0;2,4]]);
  my(star=vector(4,i,ray_slope([0,1,2,-1][i],3^[2,3,4,5][i])));
  my(rstation=[[1,0;0,3],[1,0;1,3],[1,0;2,3],[0,-3;1,0]]);
  my(res=[check(binary),check(star),check(rstation)]);
  require(res[1]==[1,2]&&res[2]==[1,9]&&res[3]==[1,3],"named examples");
  print("{\"named\":{\"trivalent_p2\":",res[1][2],",\"star_p3_depths_2_3_4_5\":",
    res[2][2],",\"rstation_p3\":",res[3][2],",\"rho_trivalent\":",rho(binary,2),
    ",\"rho_star\":",rho(star,3),"}}");
};

\\ Random families.  (a) one prime: rays <e+a f, p^k f> or <f, p^k e> from
\\ the standard vertex, which produces stars, binary hulls with inner edges
\\ of every length, and degenerate hulls.  (b) several primes at once:
\\ rays with N = 2^x 3^y 5^z, testing the global product formula.
rand_ray(p,kmax)={my(k=random(kmax+1),q=p^k);
  if(random(p+1)==0,[0,-q;1,0],[1,0;random(q),q])};
rand_mixed()={my(x=random(5),y=random(4),z=random(3),q=2^x*3^y*5^z);
  [1,0;random(q),q]};
run_random(trials)={
  my(stats=Map(),bad=0,nontriv=0,binary=0,tot=0);
  setrand(1324);
  foreach([2,3,5],p,
    for(t=1,trials,
      my(Ls=vector(4,i,rand_ray(p,6)),r=check(Ls),R=rho(Ls,p));
      tot++;if(!r[1],bad++);if(r[2]>1,nontriv++);
      \\ binary hull with positive inner edge and four leaves:
      \\ all rho_i>0 and the three pair sums d_ij+d_kl not all equal.
      my(D=matrix(4,4,i,j,dist(Ls[i],Ls[j],p)));
      my(s=[D[1,2]+D[3,4],D[1,3]+D[2,4],D[1,4]+D[2,3]]);
      if(vecmin(R)>0&&#Set(s)>1,binary++)));
  my(mbad=0,mnon=0);
  for(t=1,trials,my(Ls=vector(4,i,rand_mixed()),r=check(Ls));
    tot++;if(!r[1],mbad++);if(r[2]>1,mnon++));
  print("{\"one_prime\":{\"trials\":",3*trials,",\"mismatches\":",bad,
    ",\"nontrivial\":",nontriv,",\"four_leaf_binary_with_inner_edge\":",binary,
    "},\"mixed_primes\":{\"trials\":",trials,",\"mismatches\":",mbad,
    ",\"nontrivial\":",mnon,"}}");
  require(bad==0&&mbad==0,"mismatch");
};
iferr(run_named();run_random(1500),failure,print(failure);quit(1));
