# The three Picard points for 176c2

The three height divisors give the origin in every coordinate of the dual elliptic fivefold. The [proof and real-mean formula](../report--picard-classes-and-real-means.org) give integral principality, a separate specialization argument, and the remaining four-dimensional elliptic Green integral.

From the Othello root, use the pinned native shell and its matching Ergodis library.

    nix develop ~/src/ergodis/nix -c bash notes/C1339/stage4-picard/replay.sh --check

The certificate verifies the following at 23, 31 and 59.

- Both marked cubics and their conjugates are smooth. The existing native marking calculation constructs the 350-by-210 matrix of degree-six multiples of the five partial derivatives. Full column rank excludes a common projective zero. The square root in each row is the least positive residue, and the reciprocal marking is 27 divided by this root.
- The two infinitesimal intertwiner equations on binary forms of degrees five and one have 12 unknowns and 24 rows. Ergodis checks full column rank. The two operators are \(X\partial_Y\) and \(Y\partial_X\) in the monomial bases. Independently, an intertwiner must send the highest-weight monomial of weight five to zero in the standard representation. In characteristic zero its successive lowerings span the domain.
- For \(y^2=x^3-x^2-77x+289\), the native driver counts all affine pairs, adds the point at infinity and also counts rational roots of the cubic. The group orders are 21, 37 and 63. Each group has one point of order dividing two, the origin. The separate geometric exponent-two argument in the report therefore determines every coordinate of each reduction and certifies the lift by good reduction. This method requires no evaluation on the large Fano intersection fibres.

The computation uses existing native Ergodis matrix reduction plus exact bounded residue enumeration. The analytical part of the argument uses no numerical quadrature. In generation mode the same command with the final argument changed to --generate emits the [certificate](certificate.txt). [Input and output hashes](SHA256SUMS) · [Byte counts](sizes.txt)
