\\ Columns are rational lattice generators in fixed pairs of symplectic coordinates.
basis(columns) = {my(d=denominator(columns)); mathnf(d*columns)/d};
ensure(ok, reason) = if(!ok,error(reason));
pairBlock(weights) = {
  my(n=2*#weights, form=matrix(n,n));
  for(i=1,#weights, form[2*i-1,2*i]=weights[i]; form[2*i,2*i-1]=-weights[i]);
  form
};
blockSum(A,B) = matconcat([A,matrix(matsize(A)[1],matsize(B)[2]);matrix(matsize(B)[1],matsize(A)[2]),B]);
integralForm(F,M) = {my(G=M~*F*M); ensure(denominator(G)==1,"nonintegral form"); G};
onAxis(F,M,i) = {
  my(n=matsize(M)[1], others=select(j->j!=2*i-1 && j!=2*i,[1..n]));
  my(rows=vecextract(M,others,".."), K=matkerint(denominator(rows)*rows), G=integralForm(F,M*K));
  ensure(matsize(G)==[2,2],"axis dimension"); abs(G[1,2])
};
main() = {
  my(I=matid(4), halves=(I[,1..2]+I[,3..4])/2, C=basis(concat(I,halves)), F=pairBlock([2,2]));
  ensure(abs(matdet(integralForm(F,C)))==1,"genus two Jacobian");
  my(B=basis(concat(C,I[,1]/3)), JB=3*F);
  ensure(abs(matdet(integralForm(JB,B)))==9,"cyclic kernel on first axis");
  my(Z=I[,1..2]+2*I[,3..4], E=pairBlock([1]), M=matconcat([2*E,-E;-E,2*E]));
  my(Wform=blockSum(M,JB), glue=matconcat([Z;I[,3..4]*matdiagonal([1,-1])])/3);
  my(W=basis(concat(blockSum(I,B),glue)));
  ensure(abs(matdet(integralForm(Wform,W)))==1,"unimodular Jacobian of S3 cover");
  my(rows=(Wform*W)[1..2,], perp=W*matkerint(denominator(rows)*rows));
  my(lift=blockSum(Z,I), indices=[1,2,5,6,7,8], perpCoords=vecextract(perp,indices,".."));
  ensure(lift*perpCoords==perp,"orthogonal complement coordinates");
  my(plus=basis(concat(perpCoords,matid(6)[,1..2]/2)), plusForm=2*lift~*Wform*lift);
  my(pos=integralForm(plusForm,plus), neg=integralForm(2*F,C));
  ensure(abs(matdet(pos))==16 && abs(matdet(neg))==16,"complementary polarization kernels");
  my(globalForm=blockSum(plusForm,2*F), diagonal=matconcat([matrix(2,4);C;C])/2);
  my(ambient=basis(concat(blockSum(plus,C),diagonal)));
  ensure(abs(matdet(integralForm(globalForm,ambient)))==1,"principal ambient pairing");
  my(order=[2,1,3,4,5], degrees=vector(5,j,onAxis(globalForm,ambient,order[j])));
  ensure(degrees==[4,3,12,4,4],"unexpected degrees");
  print("{\"cover_det\":",abs(matdet(integralForm(Wform,W))),",\"eigen_dets\":[",abs(matdet(pos)),",",abs(matdet(neg)),"],\"ambient_det\":",abs(matdet(integralForm(globalForm,ambient))),",\"axis_degrees\":",degrees,"}")
};
main()
