/* Independent PARI/GP replay verifier for featured examples of the General Balancing Lemma.
 *
 * Run from repository root:
 *   nix shell nixpkgs#pari -c gp -q notes/C1324/balancing-general/replay_check.gp
 */

default(breakloop, 0);
read("notes/C1324/balancing-general/featured_witnesses.gp");

row_to_block(blocks) = {
  my(res = List());
  for(i = 1, #blocks, for(t = 1, blocks[i], listput(res, i)));
  Vec(res);
};

scale_rows(U, r2b, nvec) = {
  my(N = matsize(U)[1], m = matsize(U)[2], M = matrix(N, m));
  for(i = 1, N, for(j = 1, m, M[i, j] = nvec[r2b[i]] * U[i, j]));
  M;
};

/* Saturate full-column-rank N x m integer matrix A via PARI/GP matsnf.
 * Returns [U_sat, deg_index] where A = U_sat * M with M integral, det(M) = deg_index > 0.
 */
saturate_gp(A) = {
  my(N = matsize(A)[1], m = matsize(A)[2]);
  my(snf = matsnf(A, 1), P = snf[1], Q = snf[2], D = snf[3]);
  my(Pinv = P^(-1));
  my(Usat = vecextract(Pinv, "..", Str(N - m + 1, "..", N)));
  /* A = Usat * (D_bot * Q^(-1)) */
  my(Dbot = vecextract(D, Str(N - m + 1, "..", N), ".."));
  my(M = Dbot * Q^(-1));
  if(Usat * M != A, error("Saturation factorization failed"));
  my(detM = matdet(M));
  if(detM == 0, error("Zero determinant in saturation"));
  if(detM < 0,
    for(i = 1, N, Usat[i, 1] = -Usat[i, 1]);
    detM = -detM;
  );
  /* Verify Usat is saturated */
  if(matsnf(Usat~) != vector(m, j, 1), error("Usat not saturated"));
  [Usat, detM];
};

/* Check all m-subsets of rows in block multidegree d.
 * Returns [gcd_all_minors_U, gcd_d_minors_U, count_d_nonzero, ok_ratio]
 */
check_minors_pair(U, U2, blocks, d, C, sgn) = {
  my(N = matsize(U)[1], m = matsize(U)[2], r = #blocks);
  my(r2b = row_to_block(blocks));
  my(g_all1 = 0, g_all2 = 0, g_d1 = 0, g_d2 = 0, cnt_d = 0);
  forvec(J = vector(m, k, [1, N]),
    my(wt = vector(r, i, 0));
    for(k = 1, m, wt[r2b[J[k]]]++);
    my(v1 = matdet(vecextract(U, J, "..")));
    my(v2 = matdet(vecextract(U2, J, "..")));
    g_all1 = gcd(g_all1, v1);
    g_all2 = gcd(g_all2, v2);
    if(wt == d,
      g_d1 = gcd(g_d1, v1);
      g_d2 = gcd(g_d2, v2);
      if(v1 != 0, cnt_d++);
      if(v1 % C != 0 || v2 != sgn * (v1 / C),
        error(Str("Coordinate mismatch at J=", J, ": v1=", v1, " v2=", v2, " C=", C, " sgn=", sgn))
      );
    );
  , 2);
  if(g_all1 != 1, error("Initial U not saturated by minors"));
  if(g_all2 != 1, error("Balanced U' not saturated by minors"));
  if(g_d1 != C, error(Str("Content mismatch: expected ", C, " got ", g_d1)));
  if(g_d2 != 1, error(Str("Balanced projection not primitive: gcd=", g_d2)));
  if(cnt_d == 0, error("Zero projection in multidegree d"));
  cnt_d;
};

{
  my(total_cases = 0, total_degs = 0, total_flips = 0);
  for(ci = 1, #CASES,
    my(entry = CASES[ci]);
    my(name = entry[1], blocks = entry[2], U = entry[3], recs = entry[4]);
    my(r = #blocks, r2b = row_to_block(blocks));
    total_cases++;
    for(ri = 1, #recs,
      my(rec = recs[ri]);
      my(d = rec[1], C = rec[2], nvec = rec[3], deg_exp = rec[4]);
      /* Check gcd(n) = 1 */
      if(gcd(nvec) != 1, error("gcd(n) != 1"));
      /* Scale rows and saturate */
      my(DnU = scale_rows(U, r2b, nvec));
      my(sat = saturate_gp(DnU), Uprime = sat[1], deg_mu = sat[2]);
      if(deg_mu != deg_exp, error(Str("deg mismatch in ", name, ": ", deg_mu, " vs ", deg_exp)));
      /* Independent cohomology index check via transpose SNF */
      my(snf_t = matsnf(DnU~));
      my(idx_cohom = vecprod(snf_t));
      if(idx_cohom != deg_mu, error(Str("cohomology index mismatch in ", name)));
      /* Exact scaling identity */
      my(npow = prod(i = 1, r, nvec[i]^d[i]));
      if(npow * C != deg_mu, error(Str("scaling identity failed in ", name)));
      /* Coordinate-by-coordinate Plucker check */
      check_minors_pair(U, Uprime, blocks, d, C, 1);
      total_degs++;
      /* Odd-slot sign-flip check */
      my(odd_i = 0);
      for(i = 1, r, if(d[i] % 2 == 1, odd_i = i; break));
      if(odd_i > 0,
        my(nneg = nvec);
        nneg[odd_i] = -nneg[odd_i];
        my(DnU_neg = scale_rows(U, r2b, nneg));
        my(sat_neg = saturate_gp(DnU_neg), Uneg = sat_neg[1], deg_neg = sat_neg[2]);
        if(deg_neg != deg_mu, error("odd-flip deg mismatch"));
        check_minors_pair(U, Uneg, blocks, d, C, -1);
        total_flips++;
      );
    );
    printf("OK %-42s  checked=%2d multidegrees\n", name, #recs);
  );
  printf("REPLAY PASS: %d featured cases, %d multidegree instances, %d odd-slot sign flips verified independently in PARI/GP.\n",
         total_cases, total_degs, total_flips);
  quit;
}
