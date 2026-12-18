\\ GRH-certified class-group replay for the three BST degree-24 character fields.
\\ Uses PARI bnfinit(f, 1, [0.3, 12]), verifying all prime ideals up to Bach's
\\ GRH bound 12 * (log |D_M|)^2 (requires ERH for the Hilbert class field of M,
\\ i.e., for all unramified Hecke characters of M).

{
default(breakloop, 0);
data = read("witnesses.txt");

for(idx = 1, #data,
  name = data[idx][1];
  f = data[idx][4];
  bnf = bnfinit(f, 1, [0.3, 12]);
  if(bnf.cyc != [2] || bnf.no != 2, error("ERH class group mismatch"));
  print(name, ": PASS (Bach GRH c2=12 bnfinit cyc=", bnf.cyc, ", h=", bnf.no, ", Cl[5]=0)");
);
}
quit
