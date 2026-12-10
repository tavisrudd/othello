# C1417: monodromy decomposition of the witness set from witness_top.jl into irreducible components.
# The slice (S, s0) becomes a parameter; the square-up matrix R stays fixed (same seed and draw
# order as witness_top.jl). Each loop p0 -> p1 -> p2 -> p0 permutes the witness points of each
# irreducible component among themselves; orbits under several loops are unions of components and,
# once stable, the components (each irreducible component's monodromy group is transitive).
# Usage: ./run.sh T monodromy.jl P DIM SEED WITNESS.txt NLOOPS OUT.txt
using HomotopyContinuation, LinearAlgebra, Random, Printf

P = parse(Int, ARGS[1]); DIM = parse(Int, ARGS[2]); SEED = parse(Int, ARGS[3])
WIT = ARGS[4]; NLOOPS = parse(Int, ARGS[5]); OUT = ARGS[6]
SQ = P == 3 ? [(1, 0), (0, 1)] : [(1, 0), (0, 1), (1, 1)]
pts = [(i, j) for i in 0:P-1 for j in 0:P-1]
nr = length(SQ) * (P - 1)
@var a[1:nr] b[1:nr] Sp[1:DIM, 1:nr] sp0[1:DIM]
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
params = [vec(Sp); sp0]
F = System([Sp * a - sp0; R * E]; variables = [a; b], parameters = params)
p0 = ComplexF64[vec(S); s0]

lines = filter(l -> !startswith(l, "#"), readlines(WIT))
labels = [parse(Int, split(l)[1]) for l in lines]
W = [ComplexF64[complex(parse.(Float64, split(t, ","))...) for t in split(l)[2:end]] for l in lines]
n = length(W)
@info "witness points" n
parent = collect(1:n)
find(i) = (while parent[i] != i; parent[i] = parent[parent[i]]; i = parent[i]; end; i)
unite(i, j) = (ri = find(i); rj = find(j); ri != rj && (parent[ri] = rj))

function nearest(x)
    best, bi = Inf, 0
    for (k, w) in enumerate(W)
        d = norm(x - w, Inf)
        d < best && ((best, bi) = (d, k))
    end
    best < 1e-6 ? bi : 0
end

lrng = MersenneTwister(SEED + 7)
log = IOBuffer()
for loop in 1:NLOOPS
    p1 = randn(lrng, ComplexF64, length(p0)); p2 = randn(lrng, ComplexF64, length(p0))
    cur = W
    for (pa, pb) in ((p0, p1), (p1, p2), (p2, p0))
        r = solve(F, cur; start_parameters = pa, target_parameters = pb, show_progress = false)
        cur = [s.solution for s in path_results(r)]
    end
    lost = 0
    for (k, x) in enumerate(cur)
        j = all(isfinite, x) ? nearest(x) : 0
        j == 0 ? (lost += 1) : unite(k, j)
    end
    norb = length(unique(find.(1:n)))
    msg = @sprintf("loop %d lost %d orbits %d", loop, lost, norb)
    println(msg); println(log, msg); flush(stdout)
end
roots = find.(1:n)
open(OUT, "w") do io
    print(io, String(take!(log)))
    groups = Dict{Int,Vector{Int}}()
    for k in 1:n
        push!(get!(groups, roots[k], Int[]), k)
    end
    sizes = sort([(length(g), sort(unique(labels[g]))) for g in values(groups)]; rev = true)
    summ = Dict{Tuple{Int,Vector{Int}},Int}()
    for s in sizes
        summ[s] = get(summ, s, 0) + 1
    end
    println(io, "# orbit size, distinct-z2 labels present => count of orbits")
    for (k, v) in sort(collect(summ); by = x -> -x[1][1])
        println(io, k[1], " ", k[2], " => ", v)
    end
end
