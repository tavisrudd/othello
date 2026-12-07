# row2.g: row 2 of the avoider table (Theorem 7.6 of the source paper) and Elkies' curve X_9.
# Checks: (a) the RSZB group 9.27.0.1 (level 9, index 27) meets SL_2(Z/9) in a group of order 24
#   mapped isomorphically onto SL_2(F_3) by reduction mod 3, so it is the group G' of Elkies,
#   arXiv:math/0612734, Section 1 (all such lifts are conjugate there); also, the generators printed
#   in Section 1 of that preprint generate a group of order 648, while the same pair with T~
#   transposed generates a lift of order 24 (a misprint, recorded for the record only);
# (b) the preimage Ht_2 of the image of H_2 on the twelve C_9 lies in a conjugate of 9.27.0.1;
# (c) Ht_2 lies in a conjugate of the preimage of the normalizer of a non-split Cartan subgroup of
#   GL_2(F_3), the RSZB group 3.3.0.1.
# Run from this directory:  gap -q row2.g     (asserts abort with an error)
SizeScreen([4096, 24]);;
Read("inputs.g");

N := 9;;
reps := Concatenation(List([0..8], k -> [1, k]), List([0..2], m -> [3*m, 1]));;
norm := function(v)
  local a, c;
  a := v[1] mod N; c := v[2] mod N;
  if Gcd(a, 3) = 1 then return [1, (c * (a^-1 mod N)) mod N]; fi;
  return [(a * (c^-1 mod N)) mod N, 1];
end;;
idx := v -> Position(reps, norm(v));;
lineof := function(k) local v; v := reps[k]; return norm([v[1] mod 3, v[2] mod 3]) mod 3; end;;
lines := Set(List([1..12], k -> Set(Filtered([1..12], l -> lineof(l) = lineof(k)))));;
pt := function(k, s) return 2*(k-1) + s + 1; end;;
mv := function(g, v) return [(g[1][1]*v[1] + g[1][2]*v[2]) mod N, (g[2][1]*v[1] + g[2][2]*v[2]) mod N]; end;;
matperm := function(g)
  local img, k, s, w;
  img := [];
  for k in [1..12] do
    w := mv(g, reps[k]);
    for s in [0, 1] do img[pt(k, s)] := pt(idx(w), s); od;
  od;
  return PermList(img);
end;;
blockperm := g -> PermList(List([1..12], k -> idx(mv(g, reps[k]))));;
flip := function(a, b) return (pt(a,0), pt(a,1)) * (pt(b,0), pt(b,1)); end;;
T := [[1,1],[0,1]];; S := [[0,-1],[1,0]];; Dg := [[2,0],[0,1]];; Cc := [[1,0],[0,-1]];;
xT := matperm(T);; xS := matperm(S);; xST := matperm(S*T);; xD := matperm(Dg);;
f0 := flip(lines[1][1], lines[1][2]);;
Gam := Group(xT, xS, xD, f0);;
Geo := Group(xT, xS, f0);;
Assert(0, Size(Gam) = 2^8 * 648 and Size(Geo) = 2^8 * 324);
Msib := Group(Concatenation(List(lines, L -> [flip(L[1],L[2]), flip(L[1],L[3])])));;
Assert(0, Size(Msib) = 2^8 and IsNormal(Gam, Msib));
blocks := List([1..12], k -> [pt(k,0), pt(k,1)]);;
bhom := ActionHomomorphism(Gam, blocks, OnSets);;
PG := Image(bhom);;
Assert(0, Size(PG) = 648 and Kernel(bhom) = Msib);
Print("ok Gamma model rebuilt: |Gamma| = ", Size(Gam), ", kernel of the action on the C_9 = M_sib\n");

# GL_2(Z/9) as a permutation group on the 81 vectors of (Z/9)^2 (column vectors, g.v)
vecs := Concatenation(List([0..8], a -> List([0..8], b -> [a, b])));;
vperm := g -> PermList(List(vecs, v -> Position(vecs, mv(g, v))));;
pmat := p -> TransposedMat([vecs[Position(vecs, [1,0])^p], vecs[Position(vecs, [0,1])^p]]);;
red := g -> List(g, r -> List(r, x -> x mod N));;
GL9 := Group(List([T, S, Dg], vperm));;
Assert(0, Size(GL9) = 3888);
detp := p -> DeterminantMat(pmat(p)) mod N;;
psi := GroupHomomorphismByImages(GL9, PG, List([T, S, Dg], vperm), List([T, S, Dg], blockperm));;
Assert(0, psi <> fail and Size(Kernel(psi)) = 6);
Assert(0, ForAll([T, S, Dg, Cc, S*T], g -> blockperm(g) = Image(bhom, matperm(g))));
kers := List([[[4,0],[0,1]], [[1,3],[0,1]], [[1,0],[3,1]], [[1,0],[0,4]]], vperm);;
lift := function(r)  # level-9 full preimage of an RSZB group given by r.gens (a b c d) and r.level
  local gs, G;
  gs := List(r.gens, x -> vperm(red([[x[1], x[2]], [x[3], x[4]]])));
  if r.level = 1 then return GL9; fi;
  if r.level = 3 then gs := Concatenation(gs, kers); fi;
  G := Group(Concatenation(gs, [One(GL9)]));
  return G;
end;;
liftT := function(r)  # the transposed group
  local q;
  q := ShallowCopy(r); q.gens := List(r.gens, x -> [x[1], x[3], x[2], x[4]]);
  return lift(q);
end;;

rl0 := List(Filtered(rszb, r -> r.label in ["9.27.0.1", "3.3.0.1"]), r -> rec(r := r, G := lift(r), GT := liftT(r)));;

A := First(avoiders, a -> a.row = 2);;
H := Group(List(A.gens, PermList));;
Assert(0, Size(H) = 128);
Ht := PreImage(psi, Image(bhom, H));;
Assert(0, Size(Ht) = 48);
SL9 := Group(vperm(T), vperm(S));;
K3 := Group(kers);;
Assert(0, Size(SL9) = 648 and Size(K3) = 81);
r927 := First(rl0, x -> x.r.label = "9.27.0.1");;
G9 := Intersection(r927.G, SL9);;
Print("(a) 9.27.0.1: index ", Index(GL9, r927.G), ", meet with SL_2(Z/9) of order ", Size(G9),
      ", meeting the kernel of reduction mod 3 in ", Size(Intersection(G9, K3)), " element(s)\n");
Assert(0, Index(GL9, r927.G) = 27 and Size(G9) = 24 and Size(Intersection(G9, K3)) = 1);
Print("    printed generators of the preprint generate a group of order ",
      Size(Group(vperm([[0,2],[4,0]]), vperm([[4,1],[6,4]]))), "; with T~ transposed: ",
      Size(Group(vperm([[0,2],[4,0]]), vperm([[4,6],[1,4]]))), "\n");
Print("(b) Ht_2 lies in a conjugate of 9.27.0.1: ",
      ForAny(RightTransversal(GL9, Normalizer(GL9, r927.G)), x -> IsSubgroup(r927.G^x, Ht)) or
      ForAny(RightTransversal(GL9, Normalizer(GL9, r927.GT)), x -> IsSubgroup(r927.GT^x, Ht)), "\n");
r33 := First(rl0, x -> x.r.label = "3.3.0.1");;
Assert(0, Index(GL9, r33.G) = 3);
Print("(c) Ht_2 lies in a conjugate of 3.3.0.1: ",
      ForAny(RightTransversal(GL9, Normalizer(GL9, r33.G)), x -> IsSubgroup(r33.G^x, Ht)), "\n");
Print("done\n");
QUIT;
