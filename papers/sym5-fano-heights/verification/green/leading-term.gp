\\ PARI/GP 2.17.3. Invoke through replay.py for the two precision runs.
{
  if(version() != [2,17,3], error("PARI/GP 2.17.3 is required"));
  my(setting = getenv("SYMP5_BITS"));
  my(bits = if(setting == "128", 128, setting == "176", 176,
               error("expected 128 or 176 working bits")));
  default(nbthreads, 1);
  default(realbitprecision, bits);

  my(curve = ellinit([0,-1,0,-77,289]));
  my(ldata = lfunsympow(curve, 5));
  my(metadata = [0, [-2,-1,-1,0,0,1], 6, 2^12*11^5, 1]);
  if(ldata[2..6] != metadata, error("unexpected symmetric-power L-data"));
  printf("bits=%d coefficients=%d\n", bits, lfuncost(ldata,[0],2)[1]);
  printf("poles=%d gamma_shifts=%Ps functional_equation_weight=%d conductor=%d sign=%+d\n",
         metadata[1], metadata[2], metadata[3], metadata[4], metadata[5]);

  my(linit = lfuninit(ldata,[0],2));
  my(value = lfun(linit,3), first = lfun(linit,3,1), second = lfun(linit,3,2));
  my(tolerance = if(bits == 128, 1e-30, 1e-43));
  if(abs(value) >= tolerance || abs(first) >= tolerance,
     error("central vanishing residual exceeds tolerance"));
  printf("L(3)=%.5e\nL'(3)=%.5e\n", value, first);

  \\ For the negative-discriminant model the period lattice is tilted.
  my(w = curve.omega);
  if(curve.disc != -340736 || imag(w[1]) != 0 || real(w[1]) <= 0 ||
     abs(real(w[2]) - w[1]/2) >= tolerance || imag(w[2]) == 0,
     error("unexpected elliptic period lattice basis"));
  my(periodPlus = real(w[1]), periodMinus = abs(imag(2*w[2] - w[1])));
  my(periodDW = periodPlus^6 * periodMinus^3 / (2*Pi)^3);
  my(ratio = second / (2*periodDW));
  printf("L''(3)=%.34f\nL''(3)/2=%.34f\n", second, second/2);
  printf("Omega_plus=%.34f\nabs_Omega_minus=%.34f\n", periodPlus, periodMinus);
  printf("Omega_DW=%.34f\nL''(3)/(2*Omega_DW)=%.34f\n", periodDW, ratio);
  printf("precision_check=%.30f %.30f %.30f %.30f %.30f %.29f\n",
         second, second/2, periodPlus, periodMinus, periodDW, ratio);

  if(bits == 128,
    my(defect = lfuncheckfeq(ldata,11/10));
    if(defect > -90, error("functional equation defect exceeds 2^-90"));
    printf("lfuncheckfeq(t=11/10)=%d\n", defect);
  );
  print("ok");
}
