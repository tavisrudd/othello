\\ Run from the Othello root with PARI/GP 2.17.3.
transfer_library_only=1;
read("notes/C1311/quartet-transfer.gp");

binary_job(label,basis,rank_expected)={
  my(n=matsize(basis)[1],words=vector(matsize(basis)[2],i,select(j->basis[1+j,i]%2,[0..n-1])));
  print("{\"expected\":",rank_expected,",\"input\":{\"label\":\"",label,"\",\"coordinate_count\":",n,",\"generators\":",words,"}}");
};

check_line()={
  my(slots=vector(8,i,[1,0;i-1,64]),rows=veronese(slots,4));
  my(proper=proper_blocks(slots),base=image_cycle(slots,rows));
  my(smith_proper=concat(vector(13,i,1),[16]),smith_full=vector(14,i,1));
  require(smith_nonzero(proper)==smith_proper,"Proper-product quotient");
  rows[8,]=[0,0,0,1];
  my(direction=image_cycle(slots,rows));
  rows[8,]=[1,7,49,471];
  my(witness=image_cycle(slots,rows));
  my(b0=base[1]*base[2],b1=direction[1]*direction[2]);
  require(witness[1]*witness[2]==b0+128*b1,"Determinant pencil");
  my(v0=valuation(content(b0),2),v1=valuation(content(b1),2));
  require([v0,v1]==[24,17],"Binary contents");
  require(smith_nonzero(matconcat([proper,base[2]]))==smith_full,"Baseline image class");
  require(smith_nonzero(matconcat([proper,primitive(b1)]))==smith_proper,"Primitive direction in proper products");
  require(smith_nonzero(matconcat([proper,witness[2]]))==smith_full,"Actual perturbed image class");
  if(getenv("C1311_ASSOCIATION_RANKS")=="1",
    binary_job("proper",proper,13);
    binary_job("base",matconcat([proper,base[2]]),14);
    binary_job("direction",matconcat([proper,primitive(b1)]),13);
    binary_job("perturbed-fourfold",matconcat([proper,witness[2]]),14),
    print("{\"affine_marks\":[0,1,2,3,4,5,6,7],\"binary_depth\":6,\"last_row\":[1,7,49,471],\"proper_index\":16,\"binary_content_valuations\":[",v0,",",v1,"],\"image_lattice_index\":",witness[1],",\"projected_class_content\":",content(witness[2]),",\"index_with_actual_class\":1}"));
};
check_line();
