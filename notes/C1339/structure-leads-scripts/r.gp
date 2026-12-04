E=ellinit([0,-1,0,-77,289]);
print("N ",ellglobalred(E)[1]," j ",E.j," tors ",elltors(E)[1]);
print("rank E ",ellanalyticrank(E)[1]);
for(d=0,0,);
foreach([-11,3,-33,-1,-3],d, Et=ellinit(elltwist(E,d)); print("twist ",d," N ",ellglobalred(Et)[1]," anrank ",ellanalyticrank(Et)[1]));
quit;
