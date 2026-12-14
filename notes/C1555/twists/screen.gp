\\ PARI/GP 2.17.3. No L-series evaluations.
E = ellinit([-3024,-26136]);
N = 317499070821433344;
B = 512;
{
  if(version()!=[2,17,3],error("version"));
  my(L=lfunsympow(E,5));
  if([L[5],L[6]]!=[N,1] || ellap(E,89)!=-6,error("base"));
  print("d,N5,sign,k29,k89");
  for(d=-B,B,
    if(d==0 || d==1 || d%89==0 || !isfundamental(d),next);
    my(T=ellminimalmodel(elltwist(E,d)), M=lfunsympow(T,5));
    if(abs(M[6])!=1 || M[5]<=0,error("local data"));
    if(gcd(d,N)==1 && (M[5]!=N*d^6 || M[6]!=kronecker(d,-N)),error("coprime twist"));
    print(d,",",M[5],",",M[6],",",kronecker(d,29),",",kronecker(d,89));
  );
}
{
  print("LOCAL");
  for(i=1,5,
    my(d=[24,-3,-8,-87,-232][i],T=ellminimalmodel(elltwist(E,d)),M=lfunsympow(T,5));
    if(Vec(factor(M[5])[,1])!=[2,3,29],error("bad support"));
    print("d ",d);
    print("m 5");
    print("conductor ",M[5]);
    print("root_number ",M[6]);
    print("gamma ",strjoin(Vec(lfunparams(M)[3]),","));
    for(j=1,3,my(p=[2,3,29][j]);
      print("bad ",p," ",strjoin(Vecrev(1/lfuneuler(M,p)),","))
    );
    print("provenance PARI/GP ",version()," lfunsympow(ellinit(",Vec(T)[1..5],"), 5)");
  );
}
