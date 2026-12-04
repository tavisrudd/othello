\\ p = 23: all five classes (plus h5^-1, h3^-1 as convention probes), four markings.
\\ Run from this directory: gp -q run23.gp
SCRATCH = "/tmp/claude-1000/-home-tavis-src-othello/7be10e92-d4c2-4682-b9a8-2dc2db2a74d4/scratchpad/fixed-lines";
ENUMBIN = Str(SCRATCH, "/enumlines");
read("fixedlines.gp");
print("columns: class, #lines, Lefschetz, [orbit length, count], logs of sigma_{h,0..4} (base G_R), #lines with a skipped edge, #tangent (edge 45), #u=oo incidences (edge 45), #star inconsistencies, #g-vs-g*iota*kappa checks, G_R");
{
foreach([[9,"z"],[-9,"z"],[3,"w"],[-3,"w"]], ms, my(s = ms[1]);
  my(res = vector(7), cl = ["1","h2","h5","h5p","h3","h5inv","h3inv"]);
  for(c = 1, #cl, res[c] = doclass(23, s, cl[c], 1); print("p=23 s=", s, " (", ms[2], ") ", res[c]);
     if(res[c][2] != res[c][3], print("  *** COUNT MISMATCH")));
  my(L = vector(7, c, res[c][5]));
  print("  shapes ok: ", [L[1] == [0,0,0,0,0], L[2][1] == L[2][2] && L[2][3] == L[2][4] && L[2][5] == 0,
        L[3][2..5] == [0,0,0,0], L[4][2..5] == [0,0,0,0], L[5][1] == L[5][2] && L[5][2] == L[5][3] && L[5][4..5] == [0,0]]);
  my(r = [L[2][1], L[2][3], L[3][1], L[4][1], L[5][1]]);
  print("  r = ", r, "   8 h_2.r mod 7 = ", (8*[5,5,2,0,1]*r~) % 7, "   r1+3r2+3r3+3r4 = ", (r[1]+3*r[2]+3*r[3]+3*r[4]) % 7,
        "   [r3,r5] with h5^-1,h3^-1 instead: ", [L[6][1], L[7][1]]));
}
print("enumerator cross-check (hyperplane recursion vs brute-force echelon), [#hyp, #distinct, #brute, #distinct, equal]:");
foreach([9,-9,3,-3], s, foreach(["1","h2","h5","h5p","h3"], c, print("  s=", s, " ", c, " ", cmpenum(23, s, c))));
quit
