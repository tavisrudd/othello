\\ Lifts of a fixed nonsplit two-torsion scalar; projective Frobenius on its kernel tower.
require(ok,msg)=if(!ok,error(msg));
matrix_lifts(nu,depth)={
  my(v=[nu],m=2,next,candidate,I=matid(2));
  for(k=1,depth,
    next=List();
    for(i=1,#v,forvec(d=vector(4,j,[0,1]),
      candidate=v[i]+m*matrix(2,2,r,c,d[2*(r-1)+c]);
      if((candidate^2+candidate-I)%(2*m)==0,listput(next,candidate))));
    v=Vec(next); m*=2);
  v
};
check_stabilizer(n,nu,lifts)={
  my(m=2^n,M,commutes,criterion,total=0);
  forvec(entries=vector(4,i,[0,2*m-1]),
    M=matrix(2,2,r,c,entries[2*(r-1)+c]);
    if(matdet(M)%2 && (M*nu-nu*M)%2==0,
      commutes=1;
      for(i=1,#lifts,if((M*lifts[i]-lifts[i]*M)%(2*m)!=0,commutes=0;break));
      criterion=((M-M[1,1]*matid(2))%m==0 && (M*lifts[1]-lifts[1]*M)%(2*m)==0);
      require(commutes==criterion,"pointwise stabilizer");
      total+=commutes));
  require(total==2^(n+1),"stabilizer cardinality");
};
root_count(u,v,w,m,step)={
  my(total=0);
  \\ t=a+b*theta, theta^2=1-theta. Count u*t^2+v*t+w=0.
  forstep(a=0,m-1,step,forstep(b=0,m-1,step,
    if((u*(a^2+b^2)+v*a+w)%m==0 && (u*(2*a*b-b^2)+v*b)%m==0,total++)));
  total
};
fixed_lines(M,m)={
  root_count(-M[1,2],M[2,2]-M[1,1],M[2,1],m,1)
  + root_count(-M[2,1],M[1,1]-M[2,2],M[1,2],m,2)
};
projective_order(M,m)={
  my(A=matid(2));
  for(k=1,3*m,A=(A*M)%m;if((A-A[1,1]*matid(2))%m==0,return(k)));
  error("projective order exceeds bound")
};
main()={
  my(nu=[0,1;1,1],lifts,F1=[0,-181;1,-13],F2=matid(2)+2*[0,-81;1,-7],p,t,curve,brute,m,counts,orders);
  curve=ellinit([0,-1,0,-77,289]);
  require(curve.disc==-2^8*11^3 && curve.c4==3712,"multiplicative inertia at eleven");
  require(poldisc(x^3-x^2-77*x+289)==curve.disc/16,"two-division sign");
  for(i=1,2,p=[181,311][i];t=[-13,-12][i];
    curve=ellinit([0,-1,0,-77,289]*Mod(1,p));
    brute=1+sum(a=0,p-1,1+kronecker(a^3-a^2-77*a+289,p));
    require(ellcard(curve)==brute && brute==p+1-t,"elliptic trace");
    require(kronecker(-11,p)==1 && p%5==1,"marked residue field"));
  for(n=1,5,
    lifts=matrix_lifts(nu,n);
    require(#lifts==4^n,"transverse lines");
    if(n<=2,check_stabilizer(n,nu,lifts));
    m=2^n; counts=[fixed_lines(F1,m),fixed_lines(F2,m)];
    orders=[projective_order(F1,m),projective_order(F2,m)];
    require(counts==[2,if(n==1,5,8)],"fixed kernel counts");
    require(orders==[3*2^max(n-2,0),if(n==1,1,2^max(1,n-2))],"Frobenius orders");
    print("{\"n\":",n,",\"all_lines\":",5*4^(n-1),",\"transverse\":",#lifts,",\"fixed_181_311\":",counts,",\"orders_181_311\":",orders,"}"));
};
iferr(main(),err,print(err);quit(1));
