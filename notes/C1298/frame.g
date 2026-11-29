# Reconstruct each response pair independently with projective row vectors.
q := 29;;
F := GF(q);;
one := One(F);;
frame := IdentityMat(3,F);;
frame := Concatenation(frame,[[one,one,one]]);;
AffinePoint := n -> [QuoInt(n,q)*one,(n mod q)*one,one];;
CellIndex := function(v)
    return q*IntFFE(v[1]/v[3]) + IntFFE(v[2]/v[3]);
end;;
IsArc := A -> ForAll(Combinations(A,3), t -> not IsZero(DeterminantMat(t)));;
menu := Filtered([0..q*q-1], p -> IsArc(Concatenation(frame,[AffinePoint(p)])));;
Assert(0,Length(menu)=702);
targets := [[0,30,310,82],[0,30,646,142]];;
pairs := [];;
for index in [1..Length(targets)] do
    arc := Concatenation(frame{[1,2]},List(targets[index],AffinePoint));
    Assert(0,IsArc(arc));
    for order in Arrangements([1..6],4) do
        basis := Inverse(arc{order{[1..3]}});
        weights := arc[order[4]]*basis;
        rest := Difference([1..6],order);
        fifths := [];
        for j in rest do
            v := arc[j]*basis;
            Add(fifths,CellIndex([v[1]/weights[1],v[2]/weights[2],v[3]/weights[3]]));
        od;
        Add(pairs,[fifths[1],fifths[2],index-1]);
        Add(pairs,[fifths[2],fifths[1],index-1]);
    od;
od;
pairs := Set(pairs);;
Assert(0,Set(List(pairs,t->t[1]))=menu);
for t in pairs do
    Assert(0,IsArc(Concatenation(frame,List(t{[1,2]},AffinePoint))));
    Print(t[1]," ",t[2]," ",t[3],"\n");
od;
QUIT_GAP(0);
