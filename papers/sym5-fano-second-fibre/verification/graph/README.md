# Graph at 257 for the fibre u = 3/2

Run these commands from the paper directory. Each level includes the preceding checks.

1. Python 3.9 or later, standard library only

   ```sh
   python3 -I -B verification/graph/check.py
   ```

   Check file lengths and hashes, count the elliptic curves, verify the
   three-isogeny and scalings, derive both Lefschetz counts and reconcile
   the four stored rows. Recompute the graph value from those rows and
   check transport on the entire subgroup of order 89. This level takes
   the geometric tests, tensor identity and measured logs as inputs.

2. Add Bash, cmp, PARI/GP and Singular

   ```sh
   bash verification/graph/check.sh --geometry
   ```

   The manuscript shell supplies these programs. The script regenerates
   certificate.json in memory. Singular computes dimensions of the three
   bad affine cones for each marking. GP checks the edge charts and
   computes the oriented tensor and its comparison with the two traces.
   PARI independently transports all 88 nonidentity multiples.

3. Add a C compiler and SageMath on a system with fork

   ```sh
   bash verification/graph/check.sh --full
   ```

   On Linux with Nix and cc available, an equivalent invocation is

   ```sh
   nix shell nixpkgs#sage nixpkgs#pari nixpkgs#singular -c bash verification/graph/check.sh --full
   ```

   The Nix command uses the local nixpkgs selection. Tested with
   SageMath 10.9, PARI/GP 2.17.3 and Singular 4.4.1.
   Four workers enumerate the fixed lines, evaluate the incidences and
   regenerate rows.json in temporary storage for byte comparison.

## Reading the certificates

The scripts use z = 261 and both square roots s = ±2 modulo 257.
In rows.json the zero-based permutations 013254 and 120534 select
slots 2 and 0. The counts 69495 and 63552 include the degrees of
the closed points. Each orbit has a chord comparison on one transverse
edge. The optional direct comparison counter inside the fast incidence
routine is separate and disabled. The counts have a Lefschetz check.
There is one implementation of the full line enumeration here.

The root curve has coefficients (52,172) and generator (1,15) for
its subgroup of order 89. The incidence routine in measure.py doubles
the values. Multiplication by 3 removes the other primary component.
The log table divides by 6 modulo 89 to compensate for both factors.
For each marking the selected logs are 65 and 53. The tensor ratio
is −1, so the cup factor 4 and inverse difference factor 2 give
−8(65 + 53) = 35 modulo 89.

transport.json uses the mean of the two signed logs. Vélu at kernel
abscissa 3(z−5)(z+27), multiplication by 9 and division of coordinates
by 96² and 96³ send the generator to (235,73). Its multiple by 35
is (191,211) on y² = x³ − 3024x − 26136. This point gives the half
trace. Double it for the full trace. The scripts verify finite-field
calculations only. The passage to a global class uses the paper's
geometric and cohomological arguments.
