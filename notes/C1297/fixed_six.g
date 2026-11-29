# Independently count legal sevenths for both golden-ratio roots.
CheckSix := function(q)
    local field, one, two, roots, lambda, vertices, sixth, points, x, y, p,
          legal, counts, halfturn;
    field := GF(q);
    one := One(field);
    two := one+one;
    roots := Filtered(Elements(field), t -> t^2=t+one);
    Assert(0, not IsEmpty(roots));
    counts := [];
    for lambda in roots do
        vertices := List([one,lambda,lambda^2], t -> [t,t^-1]);
        sixth := [two,two/lambda^2];
        points := Concatenation(vertices,[sixth]);
        halfturn := p -> [lambda+two-p[1],one+two-lambda-p[2]];
        Assert(0, halfturn(vertices[1])=vertices[3] and halfturn(vertices[2])=sixth);
        legal := 0;
        for x in Elements(field) do
            for y in Elements(field) do
                if ForAll(points,p -> x<>p[1] and y<>p[2]) then
                    p := [x,y];
                    if ForAll(Combinations(points,2),
                              pair -> DeterminantMat([pair[1]-p,pair[2]-p])<>Zero(field)) then
                        legal := legal+1;
                    fi;
                fi;
            od;
        od;
        Assert(0, legal=(q-5)*(q-9));
        Add(counts,legal);
    od;
    Print(q," ",counts[1],"\n");
end;;

# Vertex order is infinity, zero, one, lambda, lambda squared, fixed sixth.
acting := Group((1,2,3,4,5),(2,5)(3,4),(3,5)(4,6));;
Assert(0, Size(acting)=60 and IsSimpleGroup(acting) and IsTransitive(acting,[1..6]));
Print("q legal_sevenths\n");
for q in [5,9,11,19,25,29,31,41,49,59,61,81,101,121] do CheckSix(q); od;
QUIT_GAP(0);
