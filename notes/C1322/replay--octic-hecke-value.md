# Independent replay of the octic Hecke certificate

On 2026-12-03 an independent operator rebuilt both native helpers and ran both production programs in the [Paper B supplement](../../papers/sym5-fano-selmer/verification/README.md#octic-hecke-value). Both outputs matched the deposited JSON byte for byte. The checkout was `13ee9cc57`, with verification files last changed at `637159b83`. All 96 entries passed the archived SHA-256 manifest.

| Regenerated output | Bytes | SHA-256 |
| --- | ---: | --- |
| `hecke_ray_character.json` | 1,371 | `648fe3e280022d500ffdb3a0d100bda36d33a3afbddd43efc034ad6430f59734` |
| `hecke_value_integral.json` | 2,431 | `193e713ffaf6e32b07b01179f6374063e867b481e82eed2caa218ca1dc84061f` |

The replay regenerated 21,336,326 rational primes through 400,000,000. The stream SHA-256 was `8d050c149263e58b3dfb6e44182a3172384cb6ac23b7ead138bd2a3790c32d38` and the moment-table SHA-256 was `de9e10c9741fd5ef719bebbc4a7e3280de62bcc5e7679195bc6d8be0861b61b9`. The ray computation recovered conductor norm 200704 and checked 48 Frobenius classes. The two quadratures independently enclosed the squared value in the intervals below, with all endpoints scaled by 10¹².

| Gamma parameter | Lower endpoint | Upper endpoint |
| ---: | ---: | ---: |
| 10 | 859331516026 | 859331530319 |
| 11 | 859331514015 | 859331532330 |

The integral-value program returned normalized rational 1 and exact denominator 6028141824 for Y. The production commands in the linked README ran under SageMath 10.9 and PARI 2.17.3 with twenty jobs, using the host GMP include and library directories for the C++ helper. The two Sage invocations and byte comparisons ran from 19:00:13 to 19:02:27 UTC after compilation. This checks reproducibility of the archived implementation and its enclosures. Independent derivation of the analytic estimates is a separate question.
