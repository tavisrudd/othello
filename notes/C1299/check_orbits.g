# Enumerate the stabilizer by frames and compare its action on all legal points.
SizeScreen([2048, 50]);;
Audit := function(q)
    local F, one, lambda, seed, axes, set, frame, base, transforms, ord, m,
          normalize, points, point, p, x, y, ix, menu, orbit, cells;
    F := GF(q);
    one := One(F);
    lambda := Minimum(Filtered([0..q-1],t->(t*t-t-1) mod q=0))*one;
    axes := IdentityMat(3,F);
    seed := Concatenation(axes{[1,2]},
             List([one,lambda,lambda^2],t->[t,1/t,one]),
             [[2*one,2*one/lambda^2,one]]);
    normalize := function(v) return v/First(v,x->not IsZero(x)); end;
    set := Set(List(seed,normalize));
    frame := function(t)
        local basis, w;
        basis := Inverse(t{[1..3]});
        w := t[4]*basis;
        return basis*DiagonalMat(List(w,Inverse));
    end;
    base := Inverse(frame(seed{[1..4]}));
    transforms := [];
    for ord in Arrangements(seed,4) do
        m := frame(ord)*base;
        if Set(List(seed,p->normalize(p*m)))=set then Add(transforms,m); fi;
    od;
    Assert(0,Length(transforms)=60);
    points := [];
    for x in [0..q-1] do for y in [0..q-1] do
        point := [x*one,y*one,one];
        if ForAll(Combinations(seed,2),t->not IsZero(DeterminantMat([t[1],t[2],point]))) then
            Add(points,point);
        fi;
    od; od;
    ix := v -> q*IntFFE(v[1]/v[3]) + IntFFE(v[2]/v[3]);
    menu := Set(List(points,ix));
    while not IsEmpty(menu) do
        p := menu[1];
        point := [QuoInt(p,q)*one,(p mod q)*one,one];
        orbit := Set(List(transforms,m->ix(point*m)));
        Assert(0,IsSubset(menu,orbit));
        Print(q," ",p);
        for x in orbit do Print(" ",x); od;
        Print("\n");
        menu:=Difference(menu,orbit);
    od;
end;;
for q in [11,19,29,31,41,59,61] do Audit(q); od;
QUIT_GAP(0);
