\\ Boundary certificates extend the common weighted Schur checker.
read("notes/C1320/six-pin-small-prime-chambers.gp");

bc_run(region,extra,expected)={
  my(r=sp_run(region,extra),p=region[1],b=region[2],g=region[3],
     vals=List(),bounds=List());
  if(#r[7],error("unverified chart or pivot inequality: ",region));
  foreach(r[2],v,
    my(c=v[1],x=v[2],y=v[3]);
    if(!region[4],c+=b*x;x=0);
    if(!region[5],c+=g*y;y=0);
    if(x,error("unexpected free-depth dependence"));
    if(c||y,listput(vals,[c,y])));
  if(Vec(vals)!=expected,error("unexpected Smith factors: ",[region,extra,Vec(vals)]));
  [region,extra,Vec(vals),r[3],r[4],r[5],r[6]]
};
bc_main()={
  my(out=List());
  for(extra=0,1,
    listput(out,bc_run([5,0,0,1,0],extra,[]));
    listput(out,bc_run([5,0,1,1,1],extra,if(extra,[],[[-1,1],[-1,1]])));
    for(g=0,2,listput(out,bc_run([2,0,g,0,0],extra,[])));
    listput(out,bc_run([2,0,3,0,1],extra,
      if(extra,[[1,0],[1,0],[1,0]],[[1,0],[1,0],[1,0],[-2,1],[-2,1]])));
    listput(out,bc_run([2,1,0,0,0],extra,[]));
    listput(out,bc_run([2,1,1,0,1],extra,if(extra,[],[[-1,1],[-1,1]])));
    listput(out,bc_run([3,0,0,0,0],extra,[]));
    listput(out,bc_run([3,0,1,0,1],extra,if(extra,[],[[-1,1],[-1,1]])));
    listput(out,bc_run([3,1,0,0,0],extra,[]));
    listput(out,bc_run([3,1,1,0,1],extra,
      if(extra,[[1,0]],[[1,0],[0,1],[0,1]]))));
  if(#out!=24,error("region coverage"));
  print("{\"schema\":1,\"regions\":",Vec(out),"}")
};
iferr(bc_main(),err,print(err);quit(1));
quit;
