\\ All three nonnegative depths on groups of sizes three, three and four.
read("notes/C1320/decet-unit-chart.gp");

three_level_check(p, order) = {
  my(groups=[[1..3],[4..6],[7..10]], shallow=groups[order[1]], deep=groups[order[3]]);
  my(weights=vector(10,i,[1,!setsearch(shallow,i),setsearch(deep,i)!=0]));
  my(specs=[[[],[],[]],[[1..6],[-1,-1,-1,-1],[1,1]],[[1..6],[0,-1,-1,-1],[1,1]]]);
  if(#shallow==3,
    my(pins=setminus([1..10],shallow));
    for(offset=-1,0, specs=concat(specs,[[pins,[-1,-1,-1],[1,offset]]]))
  );

  \\ A coordinate at its cutoff denotes the entire ray above the cutoff.
  my(cuts=if(p==2,[2,4,2],[1,1,1]), lower=List(), varies=List());
  forvec(v=vector(3,k,[0,cuts[k]]),
    listput(lower,Vec(v)~);
    listput(varies,vector(3,k,v[k]==cuts[k]))
  );
  my(open_faces=vector(#lower,k,1), records=List(), precision=1);
  forstep(j=#lower,1,-1,if(open_faces[j],
    my(sample=vector(3,k,if(varies[j][k],[6,12,24][k],lower[j][k]))~);
    my(result=chart_minor(p,weights,sample,specs),covered=0);
    for(k=1,#lower,if(open_faces[k] && chart_face(result,sample,lower[k],varies[k]),
      my(digits=chart_slope_precision(result,lower[k],varies[k]));
      if(digits, precision=max(precision,digits); open_faces[k]=0; covered++)
    ));
    listput(records,[j,result[1],covered])
  ));
  if(vecsum(open_faces),error("uncovered depth face",p,order,open_faces));
  print([p,Vec(order),#lower,precision,Vec(records)])
};

three_level_run() = {
  my(only_p=getenv("C1320_CHART_PRIME"), only_order=getenv("C1320_CHART_ORDER"), runs=0);
  foreach([2,3,5,7],p,if(!only_p || only_p==Str(p),
    for(i=1,6,if(!only_order || only_order==Str(i),
      three_level_check(p,numtoperm(3,i-1));runs++
    ))
  ));
  if(!runs,error("unknown prime or order filter"))
};
iferr(three_level_run(),err,print(err);quit(1));
quit;
