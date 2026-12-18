\\ ERH class-group replay for the three BST degree-24 character fields.
\\ Assumes ERH for Dedekind zeta / finite-order Hecke characters (PARI bnfinit).

{
data = read("notes/C1332/bst/witnesses.txt");

for(idx = 1, #data,
  name = data[idx][1];
  f = data[idx][4];
  bnf = bnfinit(f, 1);
  if(bnf.cyc != [2] || bnf.no != 2, error("ERH class group mismatch"));
  print(name, ": PASS (ERH bnfinit cyc=", bnf.cyc, ", h=", bnf.no, ", Cl[5]=0)");
);
}
quit
