\\ Four depths on the consecutive groups of sizes three, three, two and two.
read("notes/C1320/decet-unit-chart.gp");

four_level_specs(groups, order) = {
  my(extra=List());
  my(specs=[[[],[],[]],[[1..6],[-1,-1,-1,-1],[1,1]],[[1..6],[0,-1,-1,-1],[1,1]]]);
  my(shallow=groups[order[1]]);
  for(k=1,2,
    my(free=if(k==1,shallow,setunion(shallow,groups[order[2]])));
    my(pins=setminus([1..10],free));
    for(offset=-1,0,
      listput(extra,[pins,vector(#free,i,-1),[1,offset]])
    )
  );
  concat(specs,Vec(extra))
};

four_level_check(p, order) = {
  my(groups=[[1..3],[4..6],[7,8],[9,10]]);
  my(weights=vector(10,i,vector(4,k,
    sum(j=k,4,setsearch(groups[order[j]],i)!=0))));
  my(specs=four_level_specs(groups,order), corner=[4,6,6,6]~);
  my(sample=if(p<5,[8,16,24,32]~,corner));
  my(result=chart_minor(p,weights,sample,specs), varies=[1,1,1,1]);
  my(covered=chart_face(result,sample,corner,varies));
  my(digits=if(covered,chart_slope_precision(result,corner,varies),0));
  if(!covered || !digits, error("uncovered high-gap chamber",p,order));
  my(record=[p,Vec(order),result[1],covered,digits,result[2]]);
  if(p==2 && Vec(order)==[1,2,3,4],
    my(ablated=chart_minor(p,weights,sample,specs[1..3]));
    if(ablated[1]!=41,error("unexpected rank without the new pin choices"));
    record=concat(record,[ablated[1]])
  );
  print(record)
};

four_level_run() = {
  my(only_p=getenv("C1320_CHART_PRIME"), only_order=getenv("C1320_CHART_ORDER"), runs=0);
  foreach([2,3,5,7],p,if(!only_p || only_p==Str(p),
    for(i=1,24,if(!only_order || only_order==Str(i),
      four_level_check(p,numtoperm(4,i-1));runs++
    ))
  ));
  if(!runs,error("unknown prime or order filter"))
};
iferr(four_level_run(),err,print(err);quit(1));
quit;
