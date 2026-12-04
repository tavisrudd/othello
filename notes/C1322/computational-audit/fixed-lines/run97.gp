\\ p = 97: five classes for one marking SS (set before reading); no g*iota*kappa check.
\\ Run from this directory:  echo 'SS=38; read("run97.gp")' | gp -q
SCRATCH = "/tmp/claude-1000/-home-tavis-src-othello/7be10e92-d4c2-4682-b9a8-2dc2db2a74d4/scratchpad/fixed-lines";
ENUMBIN = Str(SCRATCH, "/enumlines");
read("fixedlines.gp");
{
my(res = vector(5), cl = ["1","h2","h5","h5p","h3"]);
for(c = 1, #cl, res[c] = doclass(97, SS, cl[c], 0); print("p=97 s=", SS, " ", res[c]); if(res[c][2] != res[c][3], print("  *** COUNT MISMATCH")));
my(L = vector(5, c, res[c][5]));
print("  shapes ok: ", [L[1] == [0,0,0,0,0], L[2][1] == L[2][2] && L[2][3] == L[2][4] && L[2][5] == 0,
      L[3][2..5] == [0,0,0,0], L[4][2..5] == [0,0,0,0], L[5][1] == L[5][2] && L[5][2] == L[5][3] && L[5][4..5] == [0,0]]);
my(r = [L[2][1], L[2][3], L[3][1], L[4][1], L[5][1]]);
print("  p=97 s=", SS, " r = ", r, "   8 h_6.r mod 7 = ", (8*[0,2,2,5,3]*r~) % 7);
}
quit
