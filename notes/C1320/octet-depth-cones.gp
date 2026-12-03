\\ Deterministic tests for all independent depth increases on up to three slots.
c1320_library_only=1;
read("notes/C1320/octet-association.gp");

pinnedRank(H, mask, p)={
  my(rows=select(w->!bitand(w-1,mask),[1..matsize(H)[1]]));
  matrank(Mod(matrix(#rows,matsize(H)[2],i,j,H[rows[i],j]),p))
};

octetCones(shift, delta)={
  my(rays=[0,8,13,21,26,37,38,41],depths=vector(8,i,shift+[1,3,3,0,0,3,0,4][i]), prime=2);
  depths[4]+=delta;
  my(slots=a_frames(prime,rays,depths), setup=a_setup(slots), H=setup[2]);
  my(xs=vector(8,i,[1,rays[i]]),V=a_ver(xs),W=V,u=[3,1,1],span=setup[4]);
  W[1,]=a_dd(xs[1],u); W[3,]=-V[3,]+8*a_dd(xs[3],u);
  foreach([V,W],plane,
    my(pc=a_plane_class(slots,plane));
    a_balance(slots,plane,pc);
    span=mathnf(matconcat([span,a_coords(H,setup[3],pc[3])])));
  a_require(a_smith(span)==[],"base octet not generated");
  my(passed=List(),proper=vector(255),four=List(),five=List(),six=List());
  for(s=1,254,if(hammingweight(s)%2==0,
    my(ids=a_positions(s,8));proper[s]=a_bracket_lattice(vector(#ids,j,slots[ids[j]]))));
  for(mask=1,255,if(hammingweight(mask)==3 && pinnedRank(H,mask,prime)==14,
    my(stable=1);
    for(s=1,254,if(hammingweight(s)%2==0,
      my(Hs=proper[s],ids=a_positions(s,8));
      if(pinnedRank(Hs,a_subword(mask,ids),prime)<matsize(Hs)[2],stable=0;break)));
    listput(passed,[a_positions(mask,8),stable])));
  for(mask=1,255,my(count=hammingweight(mask));
    if(count>=4 && count<=6,
      my(target=if(count==4,12,if(count==5,8,4)),rows=select(w->!bitand(w-1,mask),[1..256]));
      a_require(matrank(matrix(#rows,14,i,j,H[rows[i],j]))==target,"unexpected pin image");
      if(pinnedRank(H,mask,prime)==target,
        if(count==4,listput(four,a_positions(mask,8)),if(count==5,listput(five,a_positions(mask,8)),listput(six,a_positions(mask,8)))))));
  Str("{\"depths\":",depths,",\"base_smith\":",setup[5][1],",\"triples_and_proper_stability\":",Vec(passed),",\"four_pin_image_saturated\":",Vec(four),",\"five_pin_image_saturated\":",Vec(five),",\"six_pin_image_saturated\":",Vec(six),"}")
};
iferr(print("[",octetCones(6,0),",",octetCones(8,0),",",octetCones(6,-1),"]"),failure,print(failure);quit(1));
