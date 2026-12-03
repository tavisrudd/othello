\\ Exact binary detector in the second-order row pencil. Run from the repository root.
c1320_library_only=1;
read("notes/C1320/octet-association.gp");
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");

row_coordinates(S,q)=a_coords(S[2],S[3],a_word_dets(a_plane_columns(S[1],q)));
detected(S,x,ell)={
  my(y=x/2^valuation(content(x),2));
  return(lift(Mod(ell*a_image(S,y)~,2)));
};
pencil_test(N,change)={
  my(r=[0,8,13,21,26,37,38,41],d=vector(8,i,N+[1,3,3,0,0,3,0,4][i]),u=[3,1,1]);
  d[4]+=change;
  my(xs=vector(8,i,[1,r[i]]),sl=a_frames(2,r,d),S=a_setup(sl),V=a_ver(xs),W=V);
  W[1,]=a_dd(xs[1],u);
  my(c0=row_coordinates(S,W)); W[3,]=a_dd(xs[3],u);
  my(c1=row_coordinates(S,W),C=matconcat([c0,c1]),sc=content(C));
  C=C/sc;
  my(h=valuation(matsnf(C)[matsize(C)[1]-1],2),modulus=2^(h+1),t0=row_coordinates(S,V),iv=a_image(S,t0/content(t0)),ell=[iv[2]%2,iv[1]%2],first=List(),second=List());
  a_require(ell!=[0,0] && matrank(C)==2,"degenerate chart");
  for(k=0,modulus-1,
    if(detected(S,C*[1,k]~,ell),listput(first,k));
    if(k%2==0 && detected(S,C*[k,1]~,ell),listput(second,k)));
  W[3,]=-V[3,]+8*a_dd(xs[3],u);
  my(planes=[V,W],span=S[4],proper=proper_blocks(sl),ss=List());
  a_require(vecsort(S[5][1])==select(x->x!=1,smith_nonzero(proper)),"independent proper quotient");
  foreach(planes,q,
    my(pc=a_plane_class(sl,q),ind=image_cycle(sl,q));
    a_balance(sl,q,pc);
    span=mathnf(matconcat([span,a_coords(S[2],S[3],pc[3])]));
    proper=matconcat([proper,primitive(ind[2])]);
    a_require(a_smith(span)==select(x->x!=1,smith_nonzero(proper)),"independent plane quotient");
    listput(ss,a_smith(span)));
  a_require(a_smith(span)==[],"planes do not span");
  return(Str("{\"depths\":",d,",\"smith\":",S[5][1],",\"after_each_plane\":",Vec(ss),",\"h\":",h,",\"modulus\":",modulus,",\"detected_1_k\":",Vec(first),",\"detected_even_k_1\":",Vec(second),"}"));
};
iferr(print("[",pencil_test(6,0),",",pencil_test(8,0),",",pencil_test(6,-1),"]"),failure,print(failure);quit(1));
