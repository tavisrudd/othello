\\ Cross-check of the fast enumerator mode against hyp mode, and count-only samples at 653.
SCRATCH = "/tmp/claude-1000/-home-tavis-src-othello/7be10e92-d4c2-4682-b9a8-2dc2db2a74d4/scratchpad/fixed-lines";
ENUMBIN = Str(SCRATCH, "/enumlines2");
read("fixedlines.gp");
default(parisizemax, 2*10^9);
cmpfast(p, s, cname) = my(TW = twist(p, s, clsel(cname)), tag = Str(p, "_", s, "_", cname, "_f"), L1 = runenum(p, TW[3], tag, "hyp"), L2 = runenum(p, TW[3], tag, "fast"), S1 = Set(apply(v -> rref2(v, p), L1)), S2 = Set(apply(v -> rref2(v, p), L2))); [#L1, #S2, #L2, S1 == S2];
{
foreach([9,-9,3,-3], s, foreach(["1","h2","h5","h5p","h3"], c, print("p=23 s=", s, " ", c, " [#hyp, #fast distinct, #fast, equal] ", cmpfast(23, s, c))));
foreach(["h2","h3"], c, print("p=97 s=38 ", c, " [#hyp, #fast distinct, #fast, equal] ", cmpfast(97, 38, c)));
}
\\ count-only samples at 653 (no incidence), compared with the Lefschetz formula
{
count653(s, cname) = my(h = clsel(cname), TW = twist(653, s, h), fin = Str(SCR, "/T-653-", s, "-", cname, ".txt"), str = "653");
  foreach(TW[3], A, foreach(A, B, foreach(B, x, str = Str(str, " ", x)))); system(Str("rm -f ", fin)); write(fin, str);
  my(cnt = externstr(Str(ENUM, " fastcount < ", fin, " 2>&1 >/dev/null"))[1]);
  my(Rq = Rzc(Mod(s, 653)^2), aR = ellap(ellinit([0,0,0,Rq[1],Rq[2]])), fx = nfix(h), fx2 = nfix(pcomp(h, h)));
  [cname, s, cnt, 1 + 653^2 - 654*aR*(fx-1) + (aR^2*(fx-1)^2 - (aR^2 - 2*653)*(fx2-1))/2];
}
{
print("p=653 ", count653(51, "h2"));
print("p=653 ", count653(-231, "h3"));
}
quit
