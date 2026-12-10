# C1417: membership and multiplicity of test points on the big component Y (degree 5200).
# Y's witness points (labels >= 20 in witness_top output; one monodromy orbit, m_5_3.txt) are moved
# by a parameter homotopy to a random slice through each test point q. The number of endpoints that
# converge to q is the multiplicity of Y at q (0 means q is not on Y).
# Usage: ./run.sh T membership.jl SEED WITNESS.txt ../testpoints.txt OUT.txt [Y|tori|hex]
# For tori (degree 1 each) the count is the number of tori through q; for hex it is the sum of
# multiplicities over the hexagon spaces through q.
using HomotopyContinuation, LinearAlgebra, Random, Printf

P = 5; DIM = 3
SEED = parse(Int, ARGS[1]); WIT = ARGS[2]; TP = ARGS[3]; OUT = ARGS[4]
SEL = length(ARGS) >= 5 ? ARGS[5] : "Y"   # Y: labels >= 20; tori: label 4; hex: labels 5, 6
keep(lab) = SEL == "Y" ? lab >= 20 : SEL == "tori" ? lab == 4 : (lab == 5 || lab == 6)
SQ = [(1, 0), (0, 1), (1, 1)]
pts = [(i, j) for i in 0:P-1 for j in 0:P-1]
nr = length(SQ) * (P - 1)
@var a[1:nr] b[1:nr] Sp[1:DIM, 1:nr] sp0[1:DIM]
function ridgemat()
    M = zeros(length(pts), nr)
    for (d, (u, w)) in enumerate(SQ), (k, (i, j)) in enumerate(pts)
        t = mod(u * i + w * j, P)
        for m in 1:P-1
            M[k, (d-1)*(P-1)+m] = (t == m ? 1.0 : 0.0) - (t == 0 ? 1.0 : 0.0)
        end
    end
    M
end
M = ridgemat()
Z = 1 / P .+ M * a; Wv = 1 / P .+ M * b
E = [Z[k] * Wv[k] - 1 for k in eachindex(pts)]
rng = MersenneTwister(SEED)
cplx(n...) = randn(rng, ComplexF64, n...)
S = cplx(DIM, nr); s0 = cplx(DIM); R = cplx(2nr - DIM, length(E))
F = System([Sp * a - sp0; R * E]; variables = [a; b], parameters = [vec(Sp); sp0])
p0 = ComplexF64[vec(S); s0]
Ef = System(E; variables = [a; b])

lines = filter(l -> !startswith(l, "#"), readlines(WIT))
Y = [ComplexF64[complex(parse.(Float64, split(t, ","))...) for t in split(l)[2:end]]
     for l in lines if keep(parse(Int, split(l)[1]))]
@info "selected witness points" SEL length(Y)

trng = MersenneTwister(SEED + 99)
open(OUT, "w") do io
    for l in readlines(TP)
        parts = split(l); name = parts[1]
        z = ComplexF64[complex(parse.(Float64, split(t, ","))...) for t in parts[2:end]]
        aq = M \ (z .- 1 / P); bq = M \ (1 ./ z .- 1 / P)
        fitres = max(norm(M * aq .+ 1 / P - z, Inf), norm(M * bq .+ 1 / P - 1 ./ z, Inf))
        q = [aq; bq]
        eres = norm(Ef(q), Inf)
        Sq = randn(trng, ComplexF64, DIM, nr); pq = ComplexF64[vec(Sq); Sq * aq]
        r = solve(F, Y; start_parameters = p0, target_parameters = pq, show_progress = false)
        ends = [s.solution for s in path_results(r)]
        d = [all(isfinite, x) ? norm(x - q, Inf) : Inf for x in ends]
        c4 = count(<(1e-4), d); c3 = count(<(1e-3), d); c2 = count(<(1e-2), d)
        msg = @sprintf("%-12s fit %.1e  E(q) %.1e  converge<1e-4 %d  <1e-3 %d  <1e-2 %d  of %d", name, fitres, eres, c4, c3, c2, length(Y))
        println(msg); println(io, msg); flush(stdout)
    end
end
