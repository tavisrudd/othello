\\ Exact conductor and functional-equation metadata; run from repository root.
read("notes/C1349/scan/model.gp");
print("u\tz\tw\telliptic_conductor\tsym5_conductor\tsym5_sign\tminimal_model");
{
foreach([-11148, 11162, 22317], u,
  my(z=parameter(u), E=ellminimalmodel(curve(z)), L=lfunsympow(E,5));
  if((u-7)%11155 != 0 || parameter(27/u) != 729/z || L[4] != 6 || abs(L[6]) != 1, error("control identity failed"));
  print(u,"\t",z,"\t",729/z,"\t",ellglobalred(E)[1],"\t",L[5],"\t",L[6],"\t",E[1..5]);
);
}
quit;
