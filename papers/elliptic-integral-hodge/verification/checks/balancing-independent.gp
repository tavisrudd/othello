\\ Independent homology calculation, in the integral duals of the six test bases.
ensure(ok,msg)=if(!ok,error(msg));
rays=[[1,0],[1,2],[1,1],[1,3],[0,1],[4,1]];
complements=concat(vector(4,i,[0,1]),[[-1,0],[-1,0]]);
depths=[2,2,4,4,5,5];
slots=vector(6,i,matconcat([rays[i]~,2^depths[i]*complements[i]~]));
pairs=[[1,2,3,4,5,6],[1,2,3,5,4,6],[1,3,2,4,5,6],[1,5,2,6,3,4],[1,3,2,5,4,6]];
bracket(v,w)=v[1]*w[2]-v[2]*w[1];
match_at(u)=vector(5,k,prod(j=1,3,bracket(u[pairs[k][2*j-1]],u[pairs[k][2*j]])));
oriented(v)=if(v[select(i->v[i]!=0,[1..#v])[1]]<0,-v,v);
tests(w,adapted)=vector(6,i,if(adapted,slots[i][,1+bittest(w,i-1)],if(bittest(w,i-1),complements[i],rays[i])));
expected_line()={
  my(first=concat([0],vector(6,i,2^(i-1))));
  my(probes=matrix(7,5,i,j,match_at(tests(first[i],0))[j]),kernel=matkerint(probes));
  ensure(matsize(kernel)==[5,1],"Expected one conic from its zero and six derivatives");
  my(words=vector(64,i,match_at(tests(i-1,1))*kernel[,1]));
  return(oriented(words/content(words)));
};
homology(scale,wanted)={
  my(slot(i)=(i+1)\2,conic=matrix(6,3,i,j,scale[i]*rays[i][1]^(3-j)*rays[i][2]^(j-1)));
  my(a=matrix(12,6,i,j,
    conic[slot(i),slot(j)]*slots[slot(i)][1+(j-1)%2,1+(i-1)%2]));
  \\ These equations cut out the rational image inside the target's H_1 lattice.
  my(equations=matkerint(a~)~);
  my(connected=matkerint(equations));
  ensure(matsize(connected)==[12,6] && equations*a==matrix(6,6),"Connected image");
  my(subsets=select(m->hammingweight(m)==6,[0..4095]));
  my(full_content=0,trans=vector(64));
  for(k=1,#subsets,my(ids=select(i->bittest(subsets[k],i-1),[1..12]));
    full_content=gcd(full_content,matdet(vecextract(connected,ids,[1..6]))));
  ensure(full_content==1,"Primitive complete Pluecker vector");
  for(mask=0,63,
    my(ids=vector(6,i,2*i-1+bittest(mask,i-1)));
    trans[1+mask]=matdet(vecextract(connected,ids,[1..6])));
  my(c=content(trans),v=oriented(trans/c));
  ensure(v==wanted,"Mismatch with separately reconstructed invariant");
  return([abs(matdet(matinverseimage(connected,a))),c]);
};
run()={
  my(target=expected_line());
  my(raw=homology([1,1,1,1,1,1],target));
  my(balanced=homology([4,4,2,2,1,1],target));
  ensure(raw==[64,4] && balanced==[16384,1],"Image indices and projected contents");
  print("{\"depths\":",depths,",\"complete_minors_per_plane\":924,\"primitive_full_content\":1,\"raw_index_and_projected_content\":",raw,",\"balanced_index_and_projected_content\":",balanced,",\"oriented_primitive_matching_line\":",target,"}");
};
iferr(run(),failure,print(failure);quit(1));
