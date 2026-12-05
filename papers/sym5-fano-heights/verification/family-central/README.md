# Central sums at the rational fibre $`u=3/2`$

Run `bash verification/family-central/replay.sh` from the paper directory
with Python 3 and GNU coreutils. The curve is $`y^2=x^3-3024x-26136`$.
The ordinary window and its $`9/8`$ dilation used the same 1,890,058,240
coefficients and binary64 arithmetic. Their estimates of the symmetric-fifth
central value are −2.7429737044783641e−9 and −4.0479485972103121e−9.

The retained records come from a streaming calculation using Ergodis for
finite-field arithmetic and SYMPOW 2.023.7 for point counting and the analytic
weights. One worker handled the smooth part. Seven others partitioned the
large primes by their largest prime factor. The replay checks the interval
partition, all eight completion records, the count of 93,077,791 large
primes and the two sums of the recorded partial values. It takes those
partial values as inputs. Their difference measures empirical stability;
truncation and rounding errors have no certified total bound.
