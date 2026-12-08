# Six oscillators make a dodecahedron. Ten make a network of circles.

A short research synopsis for discussion with Steven Strogatz (not an attributed endorsement).

Consider the signed Kuramoto energy \(E=-z^*Cz/2\), where \(C\) is a real conference matrix, \(C^2=(n-1)I\), and all \(|z_i|=1\). All such networks have an exceptionally simple two-point linear spectrum. Their nonlinear landscapes need not be simple at all.

At order six, the exact 132-point real critical set has twenty minima and thirty index-one saddles; the descending saddle graph is the dodecahedron. The barrier between any two minima is \(6-\sqrt{13+16\sqrt2}\).

At order ten, the Paley matrix has six binary ground states forming a projective regular simplex. Every pair gives a circle of ground states through quadrature interpolation. An elementary rectangle lemma classifies *all* ground states: exactly fifteen circles meet at those six vertices. The ground-state space is the doubled complete graph on six vertices, and its energy is identically −15.

The central theorem unifies the optical and oscillator pictures. If two binary ground states define a cut with positive normalized exchange eigenvalues \(h_j\), then along their circle at parameter \(\tau\), each exchange eigenvalue produces the two Hessian rates

\[
\sqrt{n-1}\left(1\pm\sqrt{1-h_j\sin^2(2\tau)}\right).
\]

It is an exact rate law, not a spectral bound. The order-ten cut has three positive eigenvalues, all 8/9. The slow transverse modes vanish quadratically at binary junctions. There the effective center energy is the quartic \((13(\sum u_i^2)^2-20\sum u_i^4)/8\) on \(\sum u_i=0\); its five zero lines are precisely the five ground-state circle tangents. A symmetric trajectory converges to a binary junction with exact leading phase distance \(3\sqrt3/(5\sqrt t)\).

The mathematical program has two scalable branches. For square-order Paley matrices, the eigenspace decomposes into line-direction modes; the single-direction ground states are polygon spaces, and every genuinely two-direction flat state is a binary circle. At infinity, a reciprocal-projective compactification turns the complex equilibrium count into a cut-rank arrangement with computable excess multiplicities. The first order-ten correction already gives an exact projective degree and a sharper bound on the isolated roots. The full order-ten critical scheme and the graph-diffusion limit near the singular junctions are still open.
