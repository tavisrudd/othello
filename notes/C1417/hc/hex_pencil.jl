# C1417: rank <= 6 locus of the homogeneous hexagon block pencil N(eps) = sum_b eps_b N_b
# (eps = mu - 1, mu_b = block values of w^2; N(1) = 0). Four seeded 7 x 7 compression
# determinants (exported exactly from Singular, ../hex_pencil_dets.txt) are solved in a random
# affine chart of P^4 by a total-degree homotopy; every endpoint is tested for true rank <= 6 by SVD
# of the full 15 x 13 N(eps). Endpoints with rank <= 6 are printed with eps normalised.
# Usage: ./run.sh T hex_pencil.jl ../hex_pencil.json ../hex_pencil_dets.txt OUT.txt
using HomotopyContinuation, LinearAlgebra, Random, Printf, JSON3

d = JSON3.read(read(ARGS[1], String))
function q(x)
    p = split(String(x), "/")
    length(p) == 1 ? float(parse(Int, p[1])) : parse(Int, p[1]) / parse(Int, p[2])
end
Nbm = [[q(M[i][j]) for i in 1:15, j in 1:13] for M in d.Nb]   # 15 x 13 each
@var e[1:5]
expr = Dict(Symbol("e$i") => e[i] for i in 1:5)
function topoly(s)
    ex = Meta.parse(replace(s, "^" => "^"))
    sub(x) = x isa Symbol && haskey(expr, x) ? expr[x] : x isa Expr ? Expr(x.head, map(sub, x.args)...) : x
    eval(sub(ex))
end
dets = [topoly(l) for l in readlines(ARGS[2]) if !isempty(strip(l))]
rng = MersenneTwister(1417)
r = randn(rng, ComplexF64, 5)
F = System([dets; sum(r .* e) - 1]; variables = e)
res = solve(F; start_system = :total_degree, show_progress = false, seed = UInt32(1417))
Nof(x) = sum(x[b] * Nbm[b] for b in 1:5)
open(ARGS[3], "w") do io
    pr = path_results(res)
    println(io, "# paths $(length(pr)) finite $(nsolutions(res; only_nonsingular=false)) singular $(nsingular(res))")
    seen = Vector{Vector{ComplexF64}}()
    for s in solutions(res; only_nonsingular = false)
        sv = svdvals(Nof(s))
        sv[7] < 1e-8 * max(sv[1], 1) || continue
        v = s / s[argmax(abs.(s))]
        any(norm(v - t, Inf) < 1e-6 for t in seen) && continue
        push!(seen, v)
        println(io, @sprintf("rank %d  sigma7 %.1e  eps ", count(>(1e-8 * sv[1]), sv), sv[7]),
                join([@sprintf("%.6f%+.6fi", real(x), imag(x)) for x in v], " "))
    end
    println(io, "# distinct rank<=6 points: $(length(seen))")
end
print(read(ARGS[3], String))
