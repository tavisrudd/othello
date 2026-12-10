# C1417 attack 3: numerical witness set for the top-dimensional part of the complexified order-26
# ground locus X_C (gauge z_0 = 1), by a complete multihomogeneous homotopy (not monodromy, which
# would only see the component of its start point).
#
# Model (as gen_slice.py): AG(2,5), square forms (1,0),(0,1),(1,1); z = 1/5 + ridge(a),
# w = 1/5 + ridge(b) with zero-sum ridges (12 parameters each); X_C = {z_x w_x = 1, all 25 points}.
# Slice: DIM seeded random complex affine hyperplanes in a. Square-up: 24 - DIM random complex
# combinations of the 25 equations. Solutions are filtered against all 25 original equations.
#
# Usage (from notes/C1417/hc/):
#   JULIA_DEPOT_PATH=/tmp/persistent/tavis/julia-depot nix shell nixpkgs#julia --command \
#     taskset -c 0-2,4-14,16-23 julia --project=. -t 20 witness_top.jl P DIM SEED OUT.txt
using HomotopyContinuation, LinearAlgebra, Random, Printf

P = parse(Int, ARGS[1]); DIM = parse(Int, ARGS[2]); SEED = parse(Int, ARGS[3]); OUT = ARGS[4]
SQ = P == 3 ? [(1, 0), (0, 1)] : [(1, 0), (0, 1), (1, 1)]
pts = [(i, j) for i in 0:P-1 for j in 0:P-1]
nr = length(SQ) * (P - 1)
@var a[1:nr] b[1:nr]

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

Z = 1 / P .+ ridge(a)
Wv = 1 / P .+ ridge(b)
E = [Z[k] * Wv[k] - 1 for k in eachindex(pts)]
rng = MersenneTwister(SEED)
cplx(n...) = randn(rng, ComplexF64, n...)
S = cplx(DIM, nr); s0 = cplx(DIM)
slice = S * a - s0
R = cplx(2nr - DIM, length(E))
sq = R * E
F = System([slice; sq]; variables = [a; b], variable_groups = [a, b])
@info "solving" P DIM SEED nvars = 2nr neqs = length(F)
res = solve(F; start_system = :total_degree, show_progress = false, seed = UInt32(SEED))
sols = solutions(res; only_nonsingular = false)
Ef = System(E; variables = [a; b])
keep = [s for s in sols if norm(Ef(s), Inf) < 1e-8 && all(isfinite, s)]
# For DIM < 3 only nonsingular isolated endpoints are witness points of DIM-dimensional components;
# endpoints on higher-dimensional components lie on positive-dimensional solution sets (singular).
nonsing = Set(solutions(res; only_nonsingular = true))
nsing_on_X = count(s -> !(s in nonsing), keep)
if DIM < 3
    keep = [s for s in keep if s in nonsing]
end
# dedupe
uniq = Vector{Vector{ComplexF64}}()
for s in keep
    any(norm(s - t, Inf) < 1e-6 for t in uniq) || push!(uniq, s)
end
zf = System(Z; variables = [a; b])
open(OUT, "w") do io
    println(io, "# P=$P DIM=$DIM SEED=$SEED paths=$(length(path_results(res))) finite_sols=$(length(sols)) on_X_kept=$(length(keep)) singular_on_X=$nsing_on_X unique=$(length(uniq))")
    for s in uniq
        zz = zf(s)
        # number of distinct values of z^2 (tolerance 1e-6) as a coarse component label
        v = ComplexF64[]
        for x in zz .^ 2
            any(abs(x - y) < 1e-6 for y in v) || push!(v, x)
        end
        println(io, length(v), " ", join([@sprintf("%.12g,%.12g", real(x), imag(x)) for x in s], " "))
    end
end
println("P=$P DIM=$DIM paths=$(length(path_results(res))) finite=$(length(sols)) on_X=$(length(keep)) unique=$(length(uniq))")
