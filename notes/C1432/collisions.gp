\\ C1432 lead: primes at which special members of the A5 cubic pencil collide on X0(3) (exact).
\\ z = Hauptmodul (icosahedral-cubic-pencil); two members collide mod p iff p divides the resultant
\\ of their minimal polynomials over Q (monic integral polynomials; the cusp z = inf never collides).
\\ Replay (cwd notes/C1432): nix shell nixpkgs#pari --command gp -q -f collisions.gp < /dev/null > collisions.out
S = [["chordal z=5", 'z-5], ["conference cusp z=0", 'z], ["five-A2 z=-27", 'z+27], ["Fermat z=-3", 'z+3], ["Fricke-Fermat z=-243", 'z+243], ["z=27 (D=-12)", 'z-27], ["Klein (D=-11)", 'z^2-10*'z+729], ["Heegner D=-8", 'z^2+46*'z+729]];
for(i=1,#S, for(j=i+1,#S, r=polresultant(S[i][2],S[j][2]); print(S[i][1]," | ",S[j][1]," : ",factor(abs(r))[,1]~)));
quit;
