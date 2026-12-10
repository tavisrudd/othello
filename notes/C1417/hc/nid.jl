# C1417: full numerical irreducible decomposition of X_C (all dimensions) by regeneration
# (HomotopyContinuation.numerical_irreducible_decomposition). Model as in witness_top.jl.
# Usage: ./run.sh T nid.jl SEED OUT.txt
using HomotopyContinuation, LinearAlgebra, Random

P = 5; SEED = parse(Int, ARGS[1]); OUT = ARGS[2]
SQ = [(1, 0), (0, 1), (1, 1)]
pts = [(i, j) for i in 0:P-1 for j in 0:P-1]
nr = length(SQ) * (P - 1)
@var a[1:nr] b[1:nr]
M = zeros(length(pts), nr)
for (d, (u, w)) in enumerate(SQ), (k, (i, j)) in enumerate(pts)
    t = mod(u * i + w * j, P)
    for m in 1:P-1
        M[k, (d-1)*(P-1)+m] = (t == m ? 1.0 : 0.0) - (t == 0 ? 1.0 : 0.0)
    end
end
Z = 1 / P .+ M * a; Wv = 1 / P .+ M * b
F = System([Z[k] * Wv[k] - 1 for k in eachindex(pts)]; variables = [a; b])
Random.seed!(SEED)
N = numerical_irreducible_decomposition(F; seed = UInt32(SEED), show_progress = false)
open(OUT, "w") do io
    println(io, N)
    for (d, comps) in sort(collect(witness_sets(N)); by = first, rev = true)
        degs = sort(degree.(comps); rev = true)
        cnt = Dict{Int,Int}()
        for g in degs
            cnt[g] = get(cnt, g, 0) + 1
        end
        println(io, "dim $d: ", length(comps), " components; degree => count: ", sort(collect(cnt); rev = true))
    end
end
println(read(OUT, String))
