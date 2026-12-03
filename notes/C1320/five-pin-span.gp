\\ Integral evaluation of all 56 choices of five marked rays on three binary octets.
c1320_library_only=1;
read("notes/C1320/octet-association.gp");

pin_span(shift,offset)={
  my(rays=[0,8,13,21,26,37,38,41],depths=vector(8,i,shift+[1,3,3,0,0,3,0,4][i]));
  depths[4]+=offset;
  my(slots=a_frames(2,rays,depths),S=a_setup(slots),H=S[2],proper=S[4],span=proper);
  my(improvements=List(),cuts=0);
  for(mask=0,255,if(hammingweight(mask)==5,
    my(words=select(w->bitand(w,mask)==0,[0..255]));
    my(E=vecextract(H,apply(w->w+1,words),[1..14]));
    my(target=mathnf(E),kernel=matkerint(E));
    a_require(matsize(target)==[8,8] && matsize(kernel)==[14,6],"wrong cut ranks");
    my(image_quotient=a_smith(target^(-1)*mathnf(E*span)));
    my(enlarged=mathnf(matconcat([span,kernel])));
    a_require(a_smith(enlarged)==image_quotient,"image and integral kernel disagree");
    if(abs(matdet(enlarged))<abs(matdet(span)),
       listput(improvements,[a_positions(mask,8),image_quotient]));
    span=enlarged;cuts++));
  my(xs=vector(8,i,[1,rays[i]]),V=a_ver(xs),W=V,u=[3,1,1]);
  W[1,]=a_dd(xs[1],u);
  W[3,]=-V[3,]+8*a_dd(xs[3],u);
  my(after=List());
  foreach([V,W],plane,
    my(pc=a_plane_class(slots,plane));
    a_balance(slots,plane,pc);
    listput(after,a_smith(matconcat([span,a_coords(H,S[3],pc[3])]))));
  a_require(cuts==56,"incomplete five-pin sweep");
  return(Str("{\"depths\":",depths,",\"proper\":",a_smith(proper),",\"cuts\":",cuts,",\"improving_cuts\":",Vec(improvements),",\"quotient\":",a_smith(span),",\"after_each_single_plane\":",Vec(after),"}"));
};
iferr(print("[",pin_span(6,0),",",pin_span(8,0),",",pin_span(6,-1),"]"),err,print(err);quit(1));
quit;
