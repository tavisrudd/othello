\\ All dyadic depths in order 1,2,3,4 on groups of sizes three, three, two, two.
read("notes/C1320/decet-unit-chart.gp");

dyadic_boundary_run() = {
  my(groups=[[1..3],[4..6],[7,8],[9,10]], cuts=[3,5,5,4]);
  my(weights=vector(10,i,vector(4,k,sum(j=k,4,setsearch(groups[j],i)!=0))));
  my(specs=[[[],[],[]],[[1..6],[-1,-1,-1,-1],[1,1]],[[1..6],[0,-1,-1,-1],[1,1]]]);
  foreach([[4..10],[7..10]],pins,
    for(offset=-1,0,
      specs=concat(specs,[[pins,vector(10-#pins,i,-1),[1,offset]]])
    )
  );

  \\ The last index in each coordinate denotes the whole ray at the cutoff.
  my(points=List(), varies=List());
  forvec(v=vector(4,k,[0,cuts[k]]),
    listput(points,Vec(v)~);
    listput(varies,vector(4,k,v[k]==cuts[k]))
  );

  my(open_cells=vector(#points,k,1), remaining=#points, precision=1);
  forstep(i=#points,1,-1,if(open_cells[i],
    my(sample=vector(4,k,if(varies[i][k],[8,16,24,32][k],points[i][k]))~);
    my(result=chart_minor(2,weights,sample,specs), covered=0);
    for(k=1,#points,if(open_cells[k] && chart_face(result,sample,points[k],varies[k]),
      my(digits=chart_slope_precision(result,points[k],varies[k]));
      if(digits,precision=max(precision,digits); open_cells[k]=0; covered++)
    ));
    remaining-=covered;
    print([Vec(points[i]),Vec(sample),result[1],covered,remaining,precision,
      if(result[1]==42,result[2],[])])
  ));
  if(remaining,error("uncovered dyadic depth cell count",remaining))
};
iferr(dyadic_boundary_run(),err,print(err);quit(1));
quit;
