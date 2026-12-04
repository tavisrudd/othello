# Distinguished odd theta characteristic on the reciprocal marking

**Certified by interval exclusion, 2026-12-04.** In the unreduced period basis of the \(w=-729/11\) Jacobian, the theta characteristic with its triple point at zero is

| Dyadic graph in the six-axis source | \(a\) | \(b\) | FLINT packed index |
|---|---|---|---:|
| \(T\) | \(11110\) | \(10111\) | 983 |
| \(T^2\bmod2\) | \(11110\) | \(10001\) | 977 |

The smooth cubic Jacobian's principal theta divisor has one singular point, of multiplicity three. Since the divisor for zero characteristic is inversion invariant, its singular point is a two-torsion point. The translate with singular point at zero therefore has odd characteristic and zero theta gradient. [Smith and Varley, §5](https://msp.org/pjm/2001/201-2/pjm-v201-n2-p12-p.pdf#page=27).

The input is \(B=\texttt{build(graph, three\_line="b")}\) and \(\Omega=P_a^{-1}P_b\) for \(P=(I,3\tau I)B\), with no external symplectic reduction. The code computes every first derivative at zero in one 1,024-characteristic batch per graph, using FLINT 3.6.0 at 128 bits. The period interval is the one previously certified for \(\tau\). For each of the 495 other odd characteristics, a gradient component excludes zero. The geometric existence and uniqueness statement identifies the survivor. [FLINT theta jet convention](https://flintlib.org/doc/acb_theta/index.html).

For normalized coordinates \(z=P_a^{-1}v\), the zero test for the chosen characteristic is the zero test of the zero-characteristic theta function at \(z+(\Omega a+b)/2\). The exponential factor between the sections never vanishes. The batch function accepts normalized complex coordinates and returns outward intervals for the absolute values of the characteristic theta functions at those input doubles, over the full period interval. It leaves any separate uncertainty of the supplied elliptic logarithms and coordinates to the caller. The replay includes a two-point batch control using a zero at the origin and a nonzero comparison point on both graphs.

The command below uses the same FLINT environment documented in [the elliptic theta control](../stage4e-qmc/README.md).

```sh
bash notes/C1339/stage4e-fibre/replay-characteristic.sh |
    diff - notes/C1339/stage4e-fibre/characteristic.json
(cd notes/C1339/stage4e-fibre && sha256sum -c SHA256-characteristic)
```

The checksum manifest covers `characteristic.c` (3,321 bytes), `characteristic.py` (2,897 bytes), `replay-characteristic.sh` (577 bytes), `characteristic.json` (397 bytes), and the exact lattice module (2,533 bytes).
