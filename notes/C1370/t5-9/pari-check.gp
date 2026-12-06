\\ Full numerical run must be authorized separately; no ratio/height inputs.
\\ Default is period-only. RUN_DERIVATIVE=1 requires separate heavy authorization.
\\ PERIOD_ONLY=1 nix shell nixpkgs#pari --command gp -q notes/C1370/t5-9/pari-check.gp
\\ STACK_BYTES optional; default1.6GB. One thread. External timeout required.
default(realprecision,100);
configure()={
  my(cap=getenv("STACK_BYTES"), chars);
  if(type(cap)=="t_STR",
    chars=Vecsmall(cap);
    if(!#chars || vecmin(chars)<48 || vecmax(chars)>57,error("invalid STACK_BYTES"));
    cap=fromdigits(vector(#chars,i,chars[i]-48)),
    cap=1600000000);
  if(type(cap)!="t_INT" || cap<8000000,error("invalid STACK_BYTES"));
  default(parisizemax,cap);
};
main()={
  my(E=ellinit([0,1,0,-3232,57620]),w,L,only);
  print("PARI version = ",version());
  print("case = t5-9; minimal_model = ",E[1..5]);
  print("conductor_E = ",ellglobalred(E)[1]);
  print("discriminant = ",E.disc);
  for(i=1,4,my(p=[2,3,7,19][i]);print("local p = ",p,"; elllocalred = ",elllocalred(E,p),"; ap = ",ellap(E,p)));
  w=E.omega;
  print("Neron_lattice = ",w);
  print("u_plus = ",abs(w[1]));
  print("u_minus = ",abs(imag(w[2])));
  print("Re_w2_over_w1 = ",real(w[2])/w[1]);
  print("Omega_DW_n3 = ",2*abs(w[1])*(abs(imag(w[2])))^3/(2*Pi));
  only=getenv("RUN_DERIVATIVE");
  if(type(only)!="t_STR" || only!="1",return());
  L=lfunsympow(E,3);
  print("Sym3 conductor = ",L[5],"; weight = ",L[4],"; sign = ",L[6]);
  \\ Direct second derivative avoids retaining a reusable initialized jet.
  \\ No FE check or central/first-derivative evaluation is performed.
  print("Lsecond_at_2 = ",lfun(L,2,2));
};
iferr(configure(),failure,print("ERROR = ",failure);quit(1));
default(threadsizemax,32000000);
default(nbthreads,1);
iferr(main(),failure,print("ERROR = ",failure);quit(1));
quit(0);
