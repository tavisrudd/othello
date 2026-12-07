\\ C1390 sanity check (not paper-facing). Triples (a,l,p) quoted by Schoen, Asian J. Math. 4 (2000) 987-996, proof of (3.1)(iii), from Buhler-Schoen-Top Table 9.2.
\\ Replay from ~/src/othello: nix shell nixpkgs#pari --command gp -q notes/C1390/bst-local-group-check.gp < /dev/null
\\ PARI used because Ergodis has no finite-field point counting.
\\ E_a: y^2 = (a^2-4)x^3 + (2a^2-4a)x^2 + (a^2-4)x  (Schoen AJM 2000 (1.1)); count points mod p directly
cnt(a,p)={my(A=Mod(a,p),n=1,f);for(x=0,p-1,f=lift((A^2-4)*x^3+(2*A^2-4*A)*x^2+(A^2-4)*x);n+=1+kronecker(f,p));n};
{L=[[5,5,13],[1,7,29],[2/7,11,41],[5/2,13,43],[47,17,73]];
for(i=1,#L,my(a=L[i][1],l=L[i][2],p=L[i][3],N=cnt(a,p),ap=p+1-N);
 \\ eigenvalue conditions on Sym^3 H^1(2): alpha=p (l | N) or alpha^3=p^2
 my(r=polresultant(x^2-ap*x+p, x^3-p^2)%l);
 print([a,l,p]," #E=",N," a_p=",ap," l|#E:",N%l==0," res(charpoly,x^3-p^2) mod l=",r))}
quit
