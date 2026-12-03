read("notes/C1320/decet-unit-chart.gp");
chart_two(p,reverse) = {
  my(W=vector(10,i,[1,if(reverse,i>6,i<=6)]));
  my(specs=[[[1..6],[-1,-1,-1,-1],[1,1]],[[1..6],[0,-1,-1,-1],[1,1]],[[],[],[]]]);
  my(result=chart_cover(p,W,[6,12]~,specs,[1,1]~));
  print(concat([p,if(reverse,4,6)],result[1..4]))
};
iferr(foreach([3,5,7],p,for(reverse=0,1,chart_two(p,reverse))),err,print(err);quit(1));
quit;
