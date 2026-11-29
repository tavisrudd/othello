# Compare all ordered projective frames with the recorded delaying openings.
Audit := function(q, roots)
    local f, one, axes, normalize, frame, cell, legal, affine, standard, fifths,
          covered, i, root, pts, target, base, maps, anchors, a, matrix, t,
          menu, p, point, orbit, rows, rr;
    f:=GF(q); one:=One(f); axes:=IdentityMat(3,f);
    normalize:=v->v/First(v,x->not IsZero(x));
    frame:=function(ord)
        local m;
        m:=Inverse(ord{[1..3]});
        return m*DiagonalMat(List(ord[4]*m,Inverse));
    end;
    cell:=v->q*IntFFE(v[1]/v[3])+IntFFE(v[2]/v[3]);
    affine:=p->[QuoInt(p,q)*one,(p mod q)*one,one];
    legal:=function(seed)
        local pairs;
        pairs:=Combinations(seed,2);
        return Filtered([0..q*q-1],p->ForAll(pairs,
            t->not IsZero(DeterminantMat([t[1],t[2],affine(p)]))));
    end;
    standard:=Concatenation(axes,[[one,one,one]]);
    fifths:=legal(standard); covered:=[];
    for i in [1..Length(roots)] do
        root:=roots[i];
        pts:=Concatenation(axes{[1,2]},List(root[1],affine));
        target:=Set(List(pts,normalize));
        base:=Inverse(frame(pts{[1..4]}));
        maps:=[];
        for anchors in Arrangements(pts,4) do
            a:=frame(anchors);
            for t in Difference(pts,anchors) do AddSet(covered,cell(t*a)); od;
            matrix:=a*base;
            if Set(List(pts,p->normalize(p*matrix)))=target then Add(maps,matrix);fi;
        od;
        menu:=legal(pts); rows:=[];
        while not IsEmpty(menu) do
            p:=menu[1]; point:=affine(p);
            orbit:=Set(List(maps,m->cell(point*m)));
            Assert(0,IsSubset(menu,orbit));
            Add(rows,[p,Length(orbit)]);
            menu:=Difference(menu,orbit);
        od;
        rr:=List(root[2],row->row{[1,2]});
        Assert(0,rr=rows);
    od;
    if q=31 then Assert(0,covered=fifths); fi;
    Print("Order ",q,": all lower opening orbits checked; ",Length(covered)," frame fifths covered.\n");
end;;
