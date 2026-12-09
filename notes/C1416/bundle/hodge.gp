\\ hodge.gp -- FOLLOWUP.md sections 1.1-1.2, Hodge numbers of M_m for odd m <= 31.
\\
\\   d_p = -m + floor(m/2) + floor((m + 4p)/6),   0 <= p <= m,
\\   h^{0,m+1} = -1 - d_0,  h^{p,m+1-p} = 2 + d_{p-1} - d_p (1 <= p <= m),
\\   h^{m+1,0} = h^{0,m+1}.
\\ Checked for every odd m <= 31: total dimension 2m, symmetry h^{p,q} = h^{q,p},
\\ h^{k,k} = 2 at k = (m+1)/2 (equivalently d_{k-1} = d_k), all h >= 0.  This
\\ evaluates the stated formula; it does not verify the Deligne-lattice degree
\\ computation or the residue-image grades from which the formula is derived.
\\
\\ Output: hodge.json, keyed by m (zero-padded so that keys sort numerically).
read("common.gp");
hodge(m) =
{
  my(d = vector(m + 1, j, my(p = j - 1); -m + m\2 + (m + 4*p)\6), h, k = (m + 1)/2);
  h = concat(concat([-1 - d[1]], vector(m, p, 2 + d[p] - d[p+1])), [-1 - d[1]]);
  if (vecsum(h) != 2*m, error("dimension at m = ", m));
  if (h != Vecrev(h), error("symmetry at m = ", m));
  if (h[k+1] != 2 || d[k] != d[k+1], error("middle number at m = ", m));
  if (vecmin(h) < 0, error("negative Hodge number at m = ", m));
  [kv("degrees", d), kv("dimension", vecsum(h)), kv("hodge_numbers", h), kv("middle_hodge_number", h[k+1])];
}
{
  jsonprint(vector(16, i, my(m = 2*i - 1); kv(Strprintf("m%02d", m), hodge(m))));
}
