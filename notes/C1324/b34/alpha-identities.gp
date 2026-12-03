\\ C1324 B3 and B4: exact checks of two identities for the form alpha(v).
\\ alpha(v)(w_1..w_2m) = det(v_i (x) w_i) in the basis
\\ eps_1(x)e, eps_1(x)f, ..., eps_m(x)e, eps_m(x)f of Q^m (x) V.
\\ B3: permanent expansion over perfect matchings.
\\ B4: Gale invariance alpha(v_perp) = (-1)^m c^2 alpha(v), and for m=3 the
\\     invariant I(v) with I(v_perp) = 1/I(v).
\\ Replay (from this directory, PARI/GP 2.17.3):
\\   gp -q -s 2G alpha-identities.gp </dev/null
require(ok,why)=if(!ok,error(why));

alpha_at(v,W)={my(n=matsize(v)[1],m=matsize(v)[2]);
  matdet(matrix(n,n,r,i,my(j=(r+1)\2,k=2-(r%2));v[i,j]*W[i][k]))};
d2(a,b)=a[1]*b[2]-a[2]*b[1];
matchings(s)={my(n=#s,res=List());if(n==0,return([[]]));
  for(i=2,n,my(rest=vecextract(s,setminus([2..n],[i])));
    foreach(matchings(rest),M,listput(res,concat([[s[1],s[i]]],M))));Vec(res)};
perm(A)={my(m=matsize(A)[1]);
  sum(t=0,m!-1,my(s=numtoperm(m,t));prod(r=1,m,A[r,s[r]]))};
pfsign(M)={my(w=[]);foreach(M,p,w=concat(w,[p[1],p[2]]));permsign(Vecsmall(w))};
expansion(v,W)={my(n=matsize(v)[1],m=matsize(v)[2]);
  sum(c=1,#matchings([1..n]),my(M=matchings([1..n])[c]);
    pfsign(M)*perm(matrix(m,m,r,j,v[M[r][1],j]*v[M[r][2],j]))
      *prod(r=1,m,d2(W[M[r][1]],W[M[r][2]])))};

rv(n,m,B)=matrix(n,m,i,j,random(2*B+1)-B);
words(n)=vector(2^n,t,vector(n,i,if(bittest(t-1,i-1),[0,1],[1,0])));
alpha_vec(v)={my(n=matsize(v)[1]);apply(W->alpha_at(v,W),words(n))};
minor(v,I)=matdet(vecextract(v,I,[1..matsize(v)[2]]));
eps(I,m)=(-1)^(vecsum(I)-m*(m+1)/2);

run()={setrand(1324);
  my(perm_checks=0,gale_checks=0,out=List());
  for(m=2,4,
    for(t=1,5,
      my(v=rv(2*m,m,5),W=vector(2*m,i,[random(11)-5,random(11)-5]));
      require(alpha_at(v,W)==expansion(v,W),"permanent expansion");perm_checks++);
    for(t=1,3,
      my(v=rv(2*m,m,5));if(matrank(v)<m,next);
      my(vp=matker(v~),a=alpha_vec(v),b=alpha_vec(vp),I,Ic,c);
      forsubset([2*m,m],J,I=Vec(J);Ic=setminus([1..2*m],I);if(minor(v,Ic)!=0,break));
      c=minor(vp,I)/(eps(Ic,m)*minor(v,Ic));
      \\ complementary minors: Delta_J(vp) = c eps(J^c) Delta_{J^c}(v)
      forsubset([2*m,m],J,my(JJ=Vec(J),Jc=setminus([1..2*m],JJ));
        require(minor(vp,JJ)==c*eps(Jc,m)*minor(v,Jc),"complementary minors"));
      require(b==(-1)^m*c^2*a,"Gale invariance");gale_checks++));
  \\ m=3 invariant
  my(Iv(v)=minor(v,[1,2,3])*minor(v,[1,4,5])*minor(v,[2,4,6])*minor(v,[3,5,6])
            /(minor(v,[1,2,4])*minor(v,[1,3,5])*minor(v,[2,3,6])*minor(v,[4,5,6])));
  my(v=[1,0,0;0,1,0;0,0,1;1,1,1;1,2,3;2,-1,5],vp=matker(v~));
  my(x=Iv(v),y=Iv(vp));
  require(x*y==1&&x^2!=1,"I(v) I(v_perp) = 1");
  require(alpha_vec(vp)==(-1)^3*(minor(vp,[1,2,3])/(eps([4,5,6],3)*minor(v,[4,5,6])))^2*alpha_vec(v),"m=3 example");
  print("{\"permanent_expansion_checks\":",perm_checks,",\"gale_checks\":",gale_checks,
    ",\"m3_example\":{\"v_rows\":",Vec(v~),",\"I_v\":\"",x,"\",\"I_vperp\":\"",y,"\"}}");
};
iferr(run(),failure,print(failure);quit(1));
