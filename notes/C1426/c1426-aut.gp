\\ C1426 auxiliary (numerical): reduced automorphism group of D_h at sample members.
\\ Counts Moebius maps permuting the 6 branch points (roots of g_h(x^2)), 60-digit precision.
\\ Replay (repository root):
\\   nix shell nixpkgs#pari --command gp -q notes/C1426/c1426-aut.gp < /dev/null > notes/C1426/c1426-aut-output.txt
default(realprecision, 60);
gh(h) = 16*h*v^3 - (h^4+18*h^2-24*h-27)*v^2 - (h^4+18*h^2+24*h-27)*v - 16*h;
mob(M,z) = (M[1,1]*z+M[1,2])/(M[2,1]*z+M[2,2]);
toStd(z1,z2,z3) = [(z2-z3), -z1*(z2-z3); (z2-z1), -z3*(z2-z1)];   \\ z1,z2,z3 -> 0,1,inf
{
  foreach([2, 1/3, 7/3, 4, -1, 3], hh,
    my(r = polroots(subst(gh(hh), v, x^2)), n = 0, A = toStd(r[1], r[2], r[3]));
    forvec(ix = vector(3, k, [1,6]), if(#Set(ix) < 3, next);
      my(M = toStd(r[ix[1]], r[ix[2]], r[ix[3]])^-1 * A, ok = 1);
      for(k=1,6, my(im = mob(M, r[k])); if(vecmin(vector(6, j, abs(im - r[j]))) > 1e-40, ok = 0; break));
      n += ok);
    print("h=", hh, ": reduced automorphism group order ", n));
}
print("DONE");
