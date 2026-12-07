# C1381: modular curves of level 7 met in the report (curves over Q whose mod-7 image misses SL_2(F_7)).
# For each maximal subgroup H of GL_2(F_7) with surjective determinant not containing SL_2(F_7):
# index, genus of X_H from the action of S, ST, T on PGL_2(F_7)/H (branch points 1728, 0, oo), and
# whether H contains an element of C7 (two distinct eigenvalues in F_7 and an eigenvalue 1 on
# A = Sym^5 (x) det^-2) and an element conjugate to diag(1,-1).
# Run: gap -q level7.g
F := GF(7);; one := One(F);;
GL7 := GL(2, F);; SL7 := SL(2, F);;
S := [[0,-1],[1,0]] * one;; T := [[1,1],[0,1]] * one;; C := [[1,0],[0,-1]] * one;;
eig := g -> Filtered(Elements(F), x -> not IsZero(x) and IsZero(x^2 - TraceMat(g)*x + DeterminantMat(g)));;
inC7 := function(g)
  local ev, a, b;
  ev := eig(g);
  if Length(ev) <> 2 then return false; fi;
  a := ev[1]; b := ev[2];
  return ForAny([0..5], i -> a^(3-i) * b^(i-2) = one);
end;;
genus := function(H)
  local act, n, xs;
  act := FactorCosetAction(GL7, H);
  n := Index(GL7, H);
  # the coset action of GL_2 restricted to SL_2 must be transitive (det surjective on H)
  Assert(0, IsTransitive(Image(act, SL7), [1..n]));
  xs := [S, S*T, T];
  return (Sum(xs, x -> n - Length(Cycles(Image(act, x), [1..n]))) - 2*n) / 2 + 1;
end;;
maxs := Filtered(MaximalSubgroupClassReps(GL7), H -> not IsSubgroup(H, SL7));;
for H in maxs do
  if Size(Set(List(GeneratorsOfGroup(H), DeterminantMat)) ) = 0 then continue; fi;
  if Size(Group(List(GeneratorsOfGroup(H), DeterminantMat))) <> 6 then
    Print("H order ", Size(H), ": determinant not surjective, skipped\n"); continue;
  fi;
  Print("H order ", Size(H), " index ", Index(GL7, H), " genus ", genus(H),
        " meets C7 ", ForAny(ConjugacyClasses(H), c -> inC7(Representative(c))),
        " contains diag(1,-1)-class ", ForAny(ConjugacyClasses(H), c -> IsConjugate(GL7, Representative(c), C)),
        " structure ", StructureDescription(H), "\n");
od;
# Level 3: the normalizer of a split Cartan (mod-3 images with orbits 2+2 on the four lines).
F3 := GF(3);; GL3 := GL(2, F3);; SL3 := SL(2, F3);;
S3m := [[0,-1],[1,0]] * One(F3);; T3m := [[1,1],[0,1]] * One(F3);;
Ns3 := Group([[1,0],[0,-1]] * One(F3), [[-1,0],[0,1]] * One(F3), [[0,1],[1,0]] * One(F3));;
act3 := FactorCosetAction(GL3, Ns3);; n3 := Index(GL3, Ns3);;
Assert(0, IsTransitive(Image(act3, SL3), [1..n3]));
g3 := (Sum([S3m, S3m*T3m, T3m], x -> n3 - Length(Cycles(Image(act3, x), [1..n3]))) - 2*n3) / 2 + 1;;
Print("level 3: N_s(3) order ", Size(Ns3), " index ", n3, " genus ", g3,
      " orbits on P^1(F_3) ", SortedList(List(Orbits(Ns3, NormedRowVectors(F3^2), OnLines), Length)), "\n");
Print("done\n");
QUIT;
