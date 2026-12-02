\\ Run from the Othello root with PARI/GP. Set C1311_EDGE_RANKS=1 to emit
\\ sparse binary rank jobs for the independent Ergodis replay.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");

slot_basis(depth,slope,chart)=if(chart,[slope,-2^depth;1,0],[1,0;slope,2^depth]);
fixed_slots=[[1,0;0,2],[1,0;1,8],[1,0;3,8],[0,-8;1,0],[2,-8;1,0]];
old_plane=[2,4,8;2,8,32;1,25,625;1,35,1225;1600,-40,1;2116,-46,1];
rank_mode=getenv("C1311_EDGE_RANKS")=="1";

\\ Lift each distinguished ray within its slot, then take quadratic
\\ Veronese rows. Multiplying a row changes the actual connected image.
edge_plane(slots,weights)={
  my(rows=matrix(6,3));
  for(i=1,6,
    my(v=slots[i][,1]+i*slots[i][,2]);
    rows[i,]=2^weights[i]*[v[1]^2,v[1]*v[2],v[2]^2];
  );
  return(rows);
};
change_first_slot(words,change)={
  my(result=matrix(64,matsize(words)[2]));
  for(row=1,64,
    my(first=row-(row-1)%2);
    result[row,]=change[(row-1)%2+1,1]*words[first,]+change[(row-1)%2+1,2]*words[first+1,];
  );
  return(result);
};
rank_job(label,words,expected)={
  my(n=matsize(words)[1]);
  my(supports=vector(matsize(words)[2],i,select(j->words[j+1,i]%2,[0..n-1])));
  print("{\"expected\":",expected,",\"input\":{\"label\":\"",label,"\",\"coordinate_count\":",n,",\"generators\":",supports,"}}");
};
check_vertex(depth,slope,chart)={
  my(moving=slot_basis(depth,slope,chart),slots=concat([moving],fixed_slots));
  my(proper=proper_blocks(slots),hodge=satcols(matching_columns(slots)));
  my(lower_smith=smith_nonzero(proper),unit=vector(5,i,1));
  my(defect=vecprod(lower_smith),old=image_cycle(slots,old_plane)[2]);
  my(old_index=vecprod(smith_nonzero(matconcat([proper,old]))));
  my(tag=Str(depth,"-",slope,"-",chart),weights=[],image_index=0);
  require(lower_smith==unit || lower_smith==[1,1,1,1,2],"Unexpected proper-product quotient");
  if(rank_mode,rank_job(Str(tag,"-proper"),proper,if(defect==1,5,4)));
  if(defect==2,
    weights=if(depth==1,[1,1,0,0,0,0],[0,1,0,0,0,0]);
    my(cycle=image_cycle(slots,edge_plane(slots,weights)));
    image_index=cycle[1];
    my(augmented=matconcat([proper,cycle[2]]));
    require(smith_nonzero(augmented)==unit,"Geometric generator misses the quotient");
    if(rank_mode,
      rank_job(Str(tag,"-fixed"),matconcat([proper,old]),if(old_index==1,5,4));
      rank_job(Str(tag,"-balanced"),augmented,5);
    );
  );
  my(edge_rank=-1);
  if(depth,
    my(parent=if(depth==1,matid(2),slot_basis(depth-1,slope%2^(depth-1),chart)));
    my(change=parent^-1*moving,ambient=change_first_slot(hodge,change));
    require(denominator(change)==1 && matdet(change)==2,"Incorrect parent");
    my(hp=satcols(matching_columns(concat([parent],fixed_slots))));
    my(inclusion=matinverseimage(hp,ambient));
    require(hp*inclusion==ambient && denominator(inclusion)==1,"Hodge pullback mismatch");
    my(smith=smith_nonzero(inclusion));
    require(#smith==5 && smith[5]<=2,"Edge is not elementary");
    edge_rank=valuation(vecprod(smith),2);
    if(rank_mode,rank_job(Str(tag,"-inclusion"),inclusion,5-edge_rank));
  );
  return([depth,slope,chart,edge_rank,defect,old_index,weights,image_index]);
};

check_descendant(depth,slope,chart)={
  my(base=slot_basis(3,slope%8,chart),tip=slot_basis(depth,slope,chart));
  my(seed=concat([base],fixed_slots),slots=concat([tip],fixed_slots));
  my(hp=satcols(matching_columns(seed)),ht=satcols(matching_columns(slots)));
  my(change=base^-1*tip,degree=matdet(change),inclusion=change_first_slot(ht,change));
  my(coordinates=matinverseimage(hp,inclusion));
  require(denominator(coordinates)==1 && hp*coordinates==inclusion,"Tail inclusion mismatch");
  require(smith_nonzero(coordinates)==vector(5,i,degree),"Tail is not scalar");
  my(proper=proper_blocks(slots),defect=vecprod(smith_nonzero(proper)));
  require(defect==vecprod(smith_nonzero(proper_blocks(seed))),"Tail quotient changed");
  if(defect==2,
    my(plane=edge_plane(seed,[0,1,0,0,0,0]),witness=image_cycle(seed,plane)[2]);
    my(push=change_first_slot(Mat(witness),degree*change^-1));
    require(smith_nonzero(matconcat([proper,push]))==vector(5,i,1),"Pushforward misses tail quotient");
  );
  return([depth,slope,chart,degree,defect]);
};
check_tree()={
  my(rows=List());
  for(d=0,3,
    for(t=0,2^d-1,listput(rows,check_vertex(d,t,0)));
    if(d,forstep(t=0,2^d-1,2,listput(rows,check_vertex(d,t,1))));
  );
  require(#rows==22,"Tree ball incomplete");
  if(!rank_mode,
    my(inputs=[[12,120,0],[13,274,0],[12,117,0],[13,655,0],[14,972,1],[15,2030,1]]);
    my(tails=vector(#inputs,i,check_descendant(inputs[i][1],inputs[i][2],inputs[i][3])));
    print("{\"columns\":[\"depth\",\"slope\",\"chart\",\"edge_log2_index\",\"proper_index\",\"proper_plus_old_index\",\"witness_row_exponents\",\"witness_image_index\"],\"vertices\":",Vec(rows),",\"tail_columns\":[\"depth\",\"slope\",\"chart\",\"isogeny_degree\",\"proper_index\"],\"tails\":",tails,"}");
  );
};
iferr(check_tree(),failure,print(failure);quit(1));
