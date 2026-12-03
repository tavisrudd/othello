\\ The expansion of alpha(v) over perfect matchings with permanent
\\ coefficients, on random integral matrices and random test vectors.
\\ Run from this directory using PARI/GP 2.17.3.
require(ok,msg)=if(!ok,error(msg));
setrand(1);
det2(a,b)=a[1]*b[2]-a[2]*b[1];
matchings(s)={
  my(n=#s,res=List());
  if(n==0,return([[]]));
  for(i=2,n,my(rest=vecextract(s,setminus([2..n],[i])));
    foreach(matchings(rest),M,listput(res,concat([[s[1],s[i]]],M))));
  Vec(res)
};
permanent(A)={my(k=#A);sum(t=1,k!,my(s=numtoperm(k,t-1));prod(i=1,k,A[i,s[i]]))};
\\ Sign of the permutation listing a_1 b_1 ... a_k b_k.
matching_sign(M)=permsign(Vecsmall(concat(M)));
\\ alpha(v) at w: determinant of the columns v_i (x) w_i in the basis
\\ eps_1(x)e, eps_1(x)f, ..., eps_k(x)e, eps_k(x)f.
alpha(v,w)=matdet(matconcat(vector(#w,i,(concat(vector(#v[i,],j,v[i,j]*w[i])))~)));
expansion(v,w)={
  my(n=#w,k=n/2);
  sum(c=1,#(M=matchings([1..n])),
    my(m=M[c],A=matrix(k,k,t,j,v[m[t][1],j]*v[m[t][2],j]));
    matching_sign(m)*permanent(A)*prod(t=1,k,det2(w[m[t][1]],w[m[t][2]])))
};
run()={
  my(count=vector(3));
  for(k=2,4,for(s=1,20,
    my(v=matrix(2*k,k,i,j,random(11)-5),w=vector(2*k,i,[random(11)-5,random(11)-5]));
    require(alpha(v,w)==expansion(v,w),Str("Expansion k=",k));
    count[k-1]++));
  print("{\"cases_per_k_2_3_4\":",count,"}");
};
iferr(run(),failure,print(failure);quit(1));
