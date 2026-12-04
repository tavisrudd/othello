\\ parameter curve y^2 = z(z-5)(5z-729): scale to monic: multiply by 25: Y^2 = Z(Z-25)(Z-729) with Z=5z,Y=5y*... 
C=ellinit([0,-(25+729),0,25*729,0]);
print("C cond ",ellglobalred(C)[1]," j ",C.j);
C5=ellinit(elltwist(C,5)); print("twist5 cond ",ellglobalred(C5)[1]);
Cm=ellinit(elltwist(C,-11)); print("twist-11 cond ",ellglobalred(Cm)[1]," ",ellidentify(ellinit(ellminimalmodel(Cm))));
Cm5=ellinit(elltwist(C,-55)); print("twist-55 cond ",ellglobalred(Cm5)[1]);
E=ellinit([0,-1,0,-77,289]); print("E cond ",ellglobalred(E)[1]," j ",E.j, " ", ellidentify(E));
\\ check modular j formulas

quit;
