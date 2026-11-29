# Check the golden-ratio pentad by enumerating affine points and tangent contacts.
CountMoves := function(field, lambda)
    local elements, one, points, tangents, counts, x, y, i, j, p, r, legal, hits;
    elements := Elements(field);
    one := One(field);
    points := List([one, lambda, lambda^2], t -> [t, t^-1]);
    tangents := List(elements, t -> [t^2, t+t]);
    counts := [0, 0, 0];
    for x in elements do
        for y in elements do
            legal := ForAll(points, p -> x <> p[1] and y <> p[2]);
            for i in [1..3] do
                for j in [1..i-1] do
                    p := points[i];
                    r := points[j];
                    if (x-p[1])*(r[2]-p[2]) = (y-p[2])*(r[1]-p[1]) then
                        legal := false;
                    fi;
                od;
            od;
            if legal then
                if x*y = one then
                    counts[1] := counts[1]+1;
                else
                    hits := Number(tangents, t -> x+y*t[1] = t[2]);
                    if IsZero(y) then hits := hits+1; fi;
                    if hits = 2 then
                        counts[2] := counts[2]+1;
                    elif hits = 0 then
                        counts[3] := counts[3]+1;
                    else
                        Error("unexpected number of tangents at an off-conic point");
                    fi;
                fi;
            fi;
        od;
    od;
    return counts;
end;;

AuditField := function(q)
    local field, roots, totals, lambda, actual, squares, e, expected;
    field := GF(q);
    roots := Filtered(Elements(field), t -> t^2 = t+One(field));
    if IsEmpty(roots) then Error("field has no golden-ratio pentad"); fi;
    squares := Set(List(Elements(field), t -> t^2));
    totals := [];
    for lambda in roots do
        actual := CountMoves(field, lambda);
        e := 5*Number([lambda, One(field)-lambda, lambda*(lambda-One(field))], t -> t in squares);
        expected := [q-4, q*(q+1)/2-5*(q-1)+e, q*(q-1)/2-5*(q-1)+15-e];
        if actual <> expected then Error("prediction disagrees with enumeration"); fi;
        Add(totals, actual);
    od;
    if Size(Set(totals)) <> 1 then Error("root-dependent result"); fi;
    Print(q, " ", totals[1][1], " ", totals[1][2], " ", totals[1][3], "\n");
end;;

Print("q on_conic exterior interior\n");
for q in [5,9,11,19,25,29,31,41,49,59,61,81,101,121] do AuditField(q); od;
QUIT_GAP(0);
