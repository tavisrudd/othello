\\ Independent numerical control; directed integer intervals are supplied by period.py.
default(realprecision,85);
E=ellinit([0,0,0,26136,20555964]);
if(ellminimalmodel(E)[1..5]!=E[1..5],error("nonminimal input"));
p=ellperiods(E);
print("PARI basis: ", p);
quit;
