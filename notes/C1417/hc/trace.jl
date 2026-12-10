# C1417 closeout: linear trace test on the top-dimensional witness set from witness_top.jl.
# Parallel slices S a = s0 + t v (t in TS); each witness point is tracked from t = 0. For a union of
# whole irreducible components, the sum of the a-coordinates of its witness points is affine in t
# (a-coordinates determine the point of X: z from a, w = 1/z). A missing witness point would break
# affinity. Tested per label class: tori (4), hexagon spaces (5,6), Y (>= 20), and all together.
# Same seed and draw order as witness_top.jl, so S, s0, R match the witness file.
# Usage: ./run.sh T trace.jl P DIM SEED WITNESS.txt OUT.txt
using HomotopyContinuation, LinearAlgebra, Random, Printf

P = parse(Int, ARGS[1]); DIM = parse(Int, ARGS[2]); SEED = parse(Int, ARGS[3])
WIT = ARGS[4]; OUT = ARGS[5]
SQ = P == 3 ? [(1, 0), (0, 1)] : [(1, 0), (0, 1), (1, 1)]
pts = [(i, j) for i in 0:P-1 for j in 0:P-1]
nr = length(SQ) * (P - 1)
@var a[1:nr] b[1:nr] sp0[1:DIM]
function ridge(v)
    e = [zero(Expression) for _ in pts]
    for (d, (u, w)) in enumerate(SQ)
        xs = v[(d-1)*(P-1)+1:d*(P-1)]
        vals = [-sum(xs); xs]
        for (k, (i, j)) in enumerate(pts)
            e[k] += vals[mod(u * i + w * j, P)+1]
        end
    end
    e
end
Z = 1 / P .+ ridge(a); Wv = 1 / P .+ ridge(b)
E = [Z[k] * Wv[k] - 1 for k in eachindex(pts)]
rng = MersenneTwister(SEED)
cplx(n...) = randn(rng, ComplexF64, n...)
S = cplx(DIM, nr); s0 = cplx(DIM); R = cplx(2nr - DIM, length(E))
F = System([S * a - sp0; R * E]; variables = [a; b], parameters = sp0)
Ef = System(E; variables = [a; b])

lines = filter(l -> !startswith(l, "#"), readlines(WIT))
labels = [parse(Int, split(l)[1]) for l in lines]
W = [ComplexF64[complex(parse.(Float64, split(t, ","))...) for t in split(l)[2:end]] for l in lines]
classes = [("tori", findall(==(4), labels)), ("hexagon", findall(l -> 5 <= l <= 6, labels)),
           ("Y", findall(>=(20), labels)), ("all", collect(eachindex(labels)))]
# negative controls (must fail): Y missing one point; one hexagon space missing one of its 5 points
# (hexagon points are not grouped by component here, so use "all minus one hexagon point")
Yidx = findall(>=(20), labels); Hidx = findall(l -> 5 <= l <= 6, labels)
push!(classes, ("ctl:Y-1", Yidx[2:end]), ("ctl:all-1hex", setdiff(collect(eachindex(labels)), Hidx[1:1])))
v = randn(MersenneTwister(SEED + 99), ComplexF64, DIM)
TS = [1.0, -1.0, 0.5]
tr = Dict{Float64,Vector{Vector{ComplexF64}}}()
fails = Dict{Float64,Int}()
for t in TS
    r = solve(F, W; start_parameters = s0, target_parameters = s0 + t * v, show_progress = false)
    X = [s.solution for s in path_results(r)]
    bad = count(x -> !(all(isfinite, x) && norm(Ef(x), Inf) < 1e-8), X)
    fails[t] = bad
    tr[t] = X
    println("t=$t tracked=$(length(X)) failed_or_off_X=$bad"); flush(stdout)
end
open(OUT, "w") do io
    println(io, "# P=$P DIM=$DIM SEED=$SEED witness=$(length(W)) t=$(TS) failures=$(fails)")
    println(io, "# class npts rel_nonlinearity  (|tr(1)+tr(-1)-2tr(0)| and |tr(.5)-(tr(0)+tr(1))/2|, relative to sum |a|)")
    for (name, idx) in classes
        trace(X) = sum(x -> x[1:nr], X[idx])
        t0 = trace(W); t1 = trace(tr[1.0]); tm = trace(tr[-1.0]); th = trace(tr[0.5])
        scale = sum(x -> norm(x[1:nr], 1), W[idx])
        r1 = norm(t1 + tm - 2t0, Inf) / scale; r2 = norm(th - (t0 + t1) / 2, Inf) / scale
        msg = @sprintf("%-8s %5d  %.3e  %.3e", name, length(idx), r1, r2)
        println(msg); println(io, msg)
    end
end
