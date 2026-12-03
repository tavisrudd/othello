\\ Six independently varying binary slots on a marked elliptic octet.
c1320_library_only=1;
read("notes/C1320/octet-association.gp");

rays=[0,8,13,21,26,37,38,41];
moving=[1,2,3,4,5,8];
movingMask=sum(i=1,#moving,2^(moving[i]-1));
xs=vector(8,i,[1,rays[i]]);
veronese=a_ver(xs);
second=veronese;
second[1,]=a_dd(xs[1],[3,1,1]);
second[3,]=-veronese[3,]+8*a_dd(xs[3],[3,1,1]);
bits=matrix(256,8,w,i,bittest(w-1,i-1));
native=getenv("C1320_SIX_RANKS")=="1";
zero=vector(8);

rowsOf(A,rows)=vecextract(A,rows,[1..matsize(A)[2]]);
pinnedRows(mask)=select(w->!bitand(mask,w-1),[1..256]);
gradeRows(k)=select(w->hammingweight(bitand(movingMask,w-1))==k,[1..256]);
rankTwo(A)=matrank(Mod(A,2));
primitive(x)=x/content(x);

\\ Export the actual full-rank minor for an independent native rank check.
unitRank(A,expected,label)={
  a_require(rankTwo(A)==expected,Str("rank disagreement: ",label));
  if(native,
    my(rc=matindexrank(Mod(A,2)),M=vecextract(A,rc[1],rc[2]));
    my(cols=vector(expected,j,select(i->M[1+i,j]%2,[0..expected-1])));
    print("{\"expected\":",expected,",\"input\":{\"label\":\"",label,"\",\"coordinate_count\":",expected,",\"generators\":",cols,"}}"));
};

setup(depths)={
  baseSlots=a_frames(2,rays,depths);
  my(S=a_setup(baseSlots),cs=S[3],span=S[4]);
  baseH=S[2]; planeLines=List();
  foreach([veronese,second],plane,
    my(pc=a_plane_class(baseSlots,plane));
    a_balance(baseSlots,plane,pc);
    my(v=a_coords(baseH,cs,pc[3]));listput(planeLines,v);
    span=mathnf(matconcat([span,v])));
  a_require(a_smith(span)==[],"old classes do not generate");
  fiveK=vector(256);
  pinRanks=vector(256,i,matrank(rowsOf(baseH,pinnedRows(i-1))));
  for(mask=0,255,if(hammingweight(mask)==5,
    fiveK[mask+1]=matkerint(rowsOf(baseH,pinnedRows(mask)))));
  basisMemo=Map()
};

\\ B sends coordinates at the old base to coordinates in the new Hodge lattice.
coordinates(d)={
  my(B);if(mapisdefined(basisMemo,d,&B),return(B));
  my(weight=bits*d~,weighted=matrix(14,256,i,j,baseH[j,i]*2^weight[j]));
  B=mathnf(weighted)~;
  mapput(basisMemo,d,B);B
};

evaluation(d,B,rows)={
  my(weight=bits*d~,M=rowsOf(baseH,rows)*B^(-1));
  M=matrix(#rows,14,i,j,2^weight[rows[i]]*M[i,j]);
  a_require(denominator(M)==1,"nonintegral evaluation");
  M
};

pinned(d,mask)=rankTwo(evaluation(d,coordinates(d),pinnedRows(mask)))==pinRanks[1+mask];

\\ Transport old generators and add normalized lines and saturated five-pin kernels.
geometricSpan(B)={
  my(span=B);
  foreach(Vec(planeLines),v,span=matconcat([span,primitive(B*v)]));
  if(rankTwo(span)==14,return(span));
  for(mask=0,255,if(hammingweight(mask)==5,
    span=matconcat([span,matrixqz(B*fiveK[mask+1],-2)]);
    if(rankTwo(span)==14,return(span))));
  error("geometric classes leave a binary functional")
};

\\ Construct the top line independently as a product on six and two slots.
topProduct(slots,H)={
  my(remaining=setminus([1..8],moving),blocks=vector(6,i,slots[moving[i]]));
  my(q=matrix(6,3,i,j,rays[moving[i]]^(j-1)));
  my(six=a_word_dets(a_plane_columns(blocks,q)),two=vector(4,w,
    matdet(matconcat(vector(2,i,slots[remaining[i]][,1+bittest(w-1,i-1)])))));
  my(values=vector(256,w,six[1+a_subword(w-1,moving)]*two[1+a_subword(w-1,remaining)])~);
  a_coords(H,a_coord_setup(H),primitive(values))
};

balanced(base,offset)={
  my(B=coordinates(offset),slots=a_frames(2,rays,base+offset));
  my(H=evaluation(offset,B,[1..256]),direct=a_bracket_lattice(slots));
  a_require(mathnf(H)==direct,"word-basis change disagrees with direct saturated brackets");
  my(E0=rowsOf(H,gradeRows(0)),E1=rowsOf(H,gradeRows(1)),E2=rowsOf(H,gradeRows(2)));
  my(K=matkerint(E0),g=primitive(B*planeLines[1]));
  a_require(E0*g==0 && matsize(K)==[14,10],"six-pin kernel");
  my(cols=g);
  foreach(moving,i,my(A=rowsOf(H,pinnedRows(movingMask-2^(i-1))));
    my(L=matkerint(A));a_require(E0*L==0 && matsize(L)==[14,6],"five-pin kernel");
    cols=matconcat([cols,L]));
  my(top=topProduct(slots,H));
  a_require(E0*top==0 && E1*top==0 && matrank(E1*K)==9,"quadratic channel");
  unitRank(E0*B,4,"old-image");
  unitRank(E1*cols,9,"first-jets");
  unitRank(Mat(E2*top),1,"second-jet");
  foreach(moving,i,my(rows=select(w->bitand(w-1,movingMask)==2^(i-1),[1..256]));
    unitRank(rowsOf(H,rows)*cols,4,Str("first-jet-slot-",i)));
};

cover(d,mask)={
  my(ids=a_positions(mask,8),above=d,floor=d);
  while(!pinned(above,mask),foreach(ids,i,above[i]++));
  foreach(ids,i,while(above[i]>d[i],above[i]--;if(!pinned(above,mask),above[i]++;break)));
  my(B=coordinates(above));
  unitRank(evaluation(above,B,pinnedRows(mask)),pinRanks[1+mask],"boundary-image");
  unitRank(geometricSpan(B),14,"boundary-generators");
  listput(nodes,[mask,vector(6,i,d[moving[i]]),vector(6,i,above[moving[i]])]);
  foreach(ids,i,while(floor[i]<above[i],cover(floor,mask-2^(i-1));floor[i]++));
};

depthWeights()={
  my(shallow=setminus([1..8],moving));
  vector(#moving,k,my(i=moving[k],x=baseSlots[i][,1],D=1);
    foreach(moving,j,if(j!=i,foreach(moving,l,if(l>j && l!=i,
      D*=matdet(matconcat([baseSlots[j][,1],baseSlots[l][,1]]))))));
    valuation(D,2)+sum(j=1,2,my(S=baseSlots[shallow[j]],dual=S/matdet(S));
      min(valuation(matdet(matconcat([x,dual[,1]])),2),valuation(matdet(matconcat([x,dual[,2]])),2))))
};

family(base) = {
  setup(base);
  my(h=depthWeights(),level=vecmax(vector(6,k,base[moving[k]]+h[k])),above=zero);
  for(k=1,6,above[moving[k]]=level-base[moving[k]]-h[k]);
  balanced(base,above);nodes=List();
  my(floor=zero);
  foreach(moving,i,while(floor[i]<above[i],cover(floor,movingMask-2^(i-1));floor[i]++));
  if(!native,print("{\"base_depths\":",base,",\"height_offsets\":",h,",\"balanced_increments\":",above,",\"moving_slots\":",moving,",\"graded_ranks\":[4,9,1],\"face_ranks\":[4,4,4,4,4,4],\"boundary_nodes\":",Vec(nodes),"}"))
};

run()={
  family([7,9,9,5,6,9,6,10]);
  family([9,11,11,8,8,11,8,12])
};
iferr(run(),e,print(e);quit(1));
