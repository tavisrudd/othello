\\ Numerical PARI Mellin check, independent of the native L kernel.
\\ Keep one exact PARI coefficient vector; kernel evaluations are streamed.
default(realbitprecision,480);
default(nbthreads,1);
default(threadsizemax,16000000);
if(getenv("THETA_CASE")=="full",default(parisizemax,7000000000),default(parisizemax,1100000000));
install("c1370_stream_theta","GGGGG",,getenv("THETA_LIB"));

run()={
  my(mode=getenv("THETA_CASE"),probe=(mode=="probe"),control=(mode=="control"));
  if(!probe && !control && mode!="full",error("unknown THETA_CASE"));
  my(model=if(control,[1,0,1,17,-37],[0,1,0,-3232,57620]));
  my(L=lfunsympow(ellinit(model),3),N=L[5],root=sqrt(N),K=gammamellininvinit(L));
  if(L[6]!=1 || L[4]!=4 || L[3]!=[-1,0,0,1],error("unexpected L-data"));
  my(h=1/16,Y=20,bits=480,probeX=16,x=if(probe,probeX,1));
  my(nmax=ceil(729*root/x),tic=getwalltime(),a=lfunan(L,nmax));
  print("mode = ",mode,"; PARI = ",version(),"; N = ",N,"; last coefficient = ",nmax);
  print("coefficient_generation_ms = ",getwalltime()-tic);
  my(sum0=0.,sum2=0.,coarse0=0.,coarse2=0.,y,theta,node,weight,nn,t0=getwalltime());
  if(probe,
     theta=c1370_stream_theta(a,K,nmax,sqrt(x/root),bits);
     print("probe_x = ",x,"; theta = ",theta);
     print("sample_ms = ",getwalltime()-t0);
     return());
  for(k=0,Y/h,
     y=k*h; x=exp(y); nn=ceil(729*root/x);
     theta=c1370_stream_theta(a,K,nn,sqrt(x/root),bits);
     node=x^2*theta; weight=if(k==0,1,2);
     sum0+=weight*node; sum2+=weight*y^2*node;
     if(k%2==0,coarse0+=weight*node; coarse2+=weight*y^2*node));
  my(c=log(N)/2+1-2*Euler-2*log(2*Pi),d=Pi^2/3-1,G=N/(2*Pi^3));
  print("theta_grid = h=1/16 Y=20, nodes = ",1+Y/h);
  print("coarse_Lsecond = ",2*h*(coarse2+(c^2-d)*coarse0)/G);
  print("Lsecond_at_2 = ",h*(sum2+(c^2-d)*sum0)/G);
  print("quadrature_ms = ",getwalltime()-t0);
};
iferr(run(),failure,print("ERROR ",failure);quit(1));
quit;
