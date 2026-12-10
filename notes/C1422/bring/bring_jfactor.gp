\\ Where Bring's elliptic factor (j = -25/2) sits on X0(3) in the Hauptmodul z of the A5 pencil (exact).
\\ j(R_z) = (z+27)(z+3)^3/z (root curve), j(E_z) = (z+27)(z+243)^3/z^3 (quotient), z -> 729/z Fricke.
\\ Replay (cwd notes/C1422/bring): nix shell nixpkgs#pari --command gp -q -f bring_jfactor.gp < /dev/null > bring_jfactor.out
J = -25/2;
E = ellinit([1,0,1,-1,-2]);
print("reference curve j = ", E.j, "; torsion = ", elltors(E)[2]);
print("j(R_z) = J : ", factor((z+27)*(z+3)^3 - J*z));
print("j(E_z) = J : ", factor((z+27)*(z+243)^3 - J*z^3));
print("Fricke(-2) = ", 729/(-2));
quit;
