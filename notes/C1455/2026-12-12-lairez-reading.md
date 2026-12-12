# C1455 · Reading Lairez–Vanhove · 2026-12-12

**Full text count — 1** (LV, all 59 pages of arXiv v2). The journal text was inaccessible. Four comparators below, including the authors' data. Private source reading only. No priority verdict or forward-citation closure.

**Takeaway.** Conjecture 4.0.1 predicts a generic minimum **order** and describes the finite leading factors. It gives no general minimum polynomial degree, no recurrence-width optimization and no general disjointness or simplicity statement for the residual roots. For a comparison with one weighted series, keep two obligations separate. Prove the scalar order for that period and justify a primitive on the original polar complement if claiming (4.4).

## What v2 says

1. In §§2–4, take nonzero generic masses, dimension two, unit propagator powers, n edges, n−1 loops and t = p². Equations (4.1)–(4.4) use the projective form Ω₀/F with F = (∏xᵢ)((∑1/xᵢ)(∑mᵢ²xᵢ)−t). The later opposite sign for F makes no difference to a homogeneous annihilator. They seek least derivative order among polynomial-in-t operators with LΩ = dₓβ.
2. Equation (4.6) gives oₙ = 2ⁿ − binom(n+1, floor((n+1)/2)), n ≥ 2. For n = 2,…,7 this reads 1, 2, 6, 12, 29, 58. The heading and generic quantifier on pp. 20–21 govern the claim despite the stronger tone of the abstract. The list says shown through n = 6. §4.5 reports numerical results including order 29, head degree 521. §4.6 explicitly limits n = 7 to random fixed integer masses modulo a large prime, order 58 and degree 2273. The p. 21 reference to o₆ there conflicts with (4.6). I would cite the latter experiment only as consistency evidence. §§4.3.1, 4.4.1 describe order drops under mass identification. In particular (4.9)–(4.10) discuss equal masses separately, order n−1.
3. Equations (4.7)–(4.8) give qₒ = t^α ∏_{u∈U}(t−u) Q(t), with U the **set** of (∑εᵢmᵢ)² over all signs. Q denotes their tilde polynomial. The printed 2ⁿ counts sign vectors. Global reversal identifies pairs, giving 2^(n−1) distinct values generically. Square once. For special masses even distinct pairs can merge, or u can be zero. The set convention removes duplicates within U. It does not remove an independent t^α. Infinity is separate, explicitly present in (4.28), (4.39).
4. They locate finite non-apparent singularities at zero and the thresholds and say Q **contains** the apparent singularities. Read this as a locus description with the displayed factors. There is no formula for α, and (4.14) has no zero at t = 0 for generic masses with n = 2 edges. Thus requiring zero always to be singular or α strictly positive would already conflict with their example.

### Apparency and coincidence

In (4.21)–(4.22) the authors call the two residual roots apparent. They likewise classify the roots of degree 17 and 98 factors in §§4.3–4.4. They supply no general gcd, squarefreeness condition, collision rule or local solution test in the conjecture. The phrase about Q is weaker than saying every root exclusively represents an apparent point. The examples suggest separation in the generic cases described. They do not prove separation for all n.

**My reading.** First cancel common polynomial content of the scalar operator. Minimum order alone permits multiplying through by arbitrary polynomials. At a finite point a, the displayed product counts α if a = 0, one if a belongs to U, **plus** the valuation of Q there. The formula alone permits extra multiplicity at a listed point. Repeated or coincident factors do not give two analytic types for a single point of the same equation. Where a genuine singularity remains, do not count a superposed factor as a separate apparent point. To assert ordinary holomorphic continuation of the full scalar solution space at an apparent root, check a full local basis (including resonance, no logs or poles), or equivalent continuation data. Regularity of one branch alone cannot certify that. LV give no explicit all-solutions definition here. Compare D below for later solution-based language.

**Specialization check of the printed formula, my own.** Set all three masses to m in (4.21). Its residual quadratic becomes −3(t−m²)² and three of the four threshold entries become m². Thus even the explicit residual can coalesce with itself and with threshold factors before re-minimizing. This is neither evidence of generic coincidence nor a classification of the resulting reduced operator. For coincidence with zero, set m₃ = m₁+m₂ in the same display. The constant term vanishes and one threshold is zero. Neither substitution justifies carrying over generic local labels.

### Certificate and period

- In (1.2)–(1.5) the certificate part acts by a sum of x-divergences on the rational integrand. Equations (3.2)–(3.4), (4.4) require a global primitive β holomorphic on projective space minus XΓ, the original polar locus. The rational reduction uses only that support in x. Higher powers of its denominator are allowed. The restriction concerns the integration variables at generic parameters. It does not impose a ban on rational parameter coefficients. An identity on a smaller open set, e.g. after cutting out extra coordinate divisors, needs an extension or another argument.
- Degree correction inferred from (2.4), (3.8)–(3.10). On projective space Ω has degree n−1, β degree n−2 and the cycle dimension n−1. Page 13 calls β an (n−1)-form and uses an n-cycle there. Those latter degrees fit the affine lift with n-form and lifted n-cycle. Keep the conventions separate.
- The obstruction is concrete. In (3.5)–(3.7) a primitive acquires an extra hyperplane pole. In (5.6)–(5.9) they reject the triangle certificate with x₂ = 5 and obtain order one with a regular certificate. Cancellation after differentiation cannot validate Stokes on a cycle meeting the new pole. Equations (3.18)–(3.21) explain the use of Jacobian syzygies. For a small sunset example see (4.15)–(4.16). Page 22 speaks of certificates evaluated but omitted, p. 52 of saving their computation. I infer a requirement of existence, with reduction capable of witnessing exactness, not a claim that explicit general primitives were published.
- Exactness annihilates closed-cycle periods. The simplex has boundary and generally gives (1.6) with a source. Page 22 also identifies the minimal operator with an annihilator of the large-t torus series (4.11). The printed sum lacks mass weights and uses inconsistent upper indices. V (35)–(36) explicitly gives the squared multinomial times ∏mᵢ^(2rᵢ), ∑rᵢ = k, at t^(−k−1), up to period normalization. This is the relevant closed period.
- **Inference for C1455.** A scalar relation on this series gives no primitive by itself. The certified order bounds the one-period minimum from above. Equality follows, for example, if that period independently needs the certified order, or by irreducibility for a nonzero solution (LV p. 15). Reducibility alone does not settle minimality. One needs separate arguments to transfer a scalar or recurrence statement across these boundaries.

## Checks on the printed factors

I checked the following against v2 page images and repository R. These are transcription and normalization checks only, without replaying any operator computation.

| v2 | Conflict | What R actually displays |
|---|---|---|
| p. 25 (4.26)–(4.28) | 21+6 = 27, but 1+8+17 = 26. The μ entries already include a square and are squared again. | PF3 q6 has outer t² with a nonzero generic constant inside and ends in −2070 t^25 inside, divided by 6. This fits 2+8+17 = 27. Lower entries contain inverse powers inside, so the outer t² alone is no common-content test. |
| pp. 28–29 (4.37)–(4.39) | 109+12 = 121, but 12+16+98 = 126. Again (4.38) already squares the sums. | PF4 numerical q12 shows t^11 times degree 98 and 16 factors. Its q0 has a nonzero constant in the numerator over t. Clearing that denominator by t gives head degree 126, consistent with the product. This is a single file, not a generic degree proof. |

These observations favor the single square of (4.8) and explain why reading degrees off the prose is unsafe. They are my reconciliation, not an author erratum.

## Source and query ledger

Accessed 2026-12-12. SHA-256 throughout. PDF access via /tmp/persistent/tavis/lit-search, after reading its README and notes/literature-audit-conventions.md. Lookup command for each key below was `python3 /tmp/persistent/tavis/lit-search/bin/litcache.py get KEY`. Version-specific key arXiv:2209.10962v2 missed, unversioned key hit and title page verified. All four cached PDF hashes checked locally. Text locators included apparent, coincid, Lairez, sunset, sunrise, Picard–Fuchs, conjecture and the cited reference numbers. No separate access to works merely appearing in bibliographies.

**LV · full text.** P. Lairez and P. Vanhove, Algorithms for minimal Picard-Fuchs operators of Feynman integrals, arXiv:2209.10962 v2, 16 March 2023, 503738f9aee64b767ba5e93bcd1ff9ea0eff763a40d177564c14fc78df00f717. Read cached PDF via Poppler layout extraction in consecutive pp. 1–7, 8–14, 15–21, 22–27, 28–34, 35–41, 42–48, 49–54, 55–59 including references. Rechecked rendered portions pp. 13, 21, 22, 25, 28. Reliance on §§1–4, §§5–5.1 and §7 as pinpointed above. §6 provides other graph examples.

**Version and correction records · abstract/metadata only** for each of the following. Direct web.run opens of https://arxiv.org/abs/2209.10962 (version history and comments, v2 described as forthcoming with minor corrections and updated references) and https://link.springer.com/article/10.1007/s11005-023-01661-3 (subscription preview, Letters in Mathematical Physics 113, article 37, 29 March 2023). DOI cache key 10.1007/s11005-023-01661-3 missed. Direct GET https://link.springer.com/content/pdf/10.1007/s11005-023-01661-3.pdf returned HTML preview even with HTTP 200. **Journal body NOT COVERED**. No assertion that the displays or numbering survived publication.

Direct GET https://api.crossref.org/works/10.1007/s11005-023-01661-3 returned the matching DOI, no update-to or updated-by value and empty relation object. Also checked the same URL with /transform/application/vnd.crossref.unixref+xml for update_type. No linked correction surfaced in these checks. This cannot exclude separate notices or silent revisions. Non-PDF responses retained in the cache subdirectory C1455-lairez-20261212 with SHA256SUMS, outside the PDF-only ingest tool.

- j (Springer HTML) d80909d6c9c1c0fd227e8f4e855d27ed3865d226e551d1c2242f547369e8e231
- cr (Crossref JSON) 94dfcc9e7e8f4d1748d022faa48cfdb8402ebde974c1182eee93f213f9d67969
- crx (Crossref XML) b88db6e0b85755cb6b046a35fc7d7cc8c55403ca67eccc59252dbbb81fb3e44a

### Four comparators

1. **V · partial.** P. Vanhove, The multiloop sunset to all orders, arXiv:2603.03183 v2, c0d096179ad2dfe8d82cf7d44290a033ad16c8538eb8fa63900d73b974b8915b. Cached PDF pp. 8–9 §§3.1–3.4 through (43), opening of Remark 5.1 p. 17 and bibliography [36], [38], [39]–[40], [46]. Cites LV as [36] in the discussion of (32). Repeats the order with L = n−1. Equation (33) runs over **all** signs, so opposite signs repeat factors. Use it for the locus only. The passage does not establish minimality, residual coprimality or multiplicities in a primitive head. Remark 5.1's absence of apparent singularities concerns equal masses.
2. **D · partial.** L. de la Cruz and P. Vanhove, Algorithm for differential equations for Feynman integrals in general dimensions, arXiv:2401.09908 v2, ca43bde2a12c449027b0f7275d4afa260bd2331b7d7975a4ec6573e28aa71574. Cached extraction, title/abstract opening, contents, §5.1.2 around (5.21)–(5.22), §6.1.2 end (6.15)–(6.17), §7.3 following (7.2) and opening of §7.4, reference [46]. Identifies LV's order-six operator in the ε⁰ factorization. The deformed order-eleven head uses eight once-squared thresholds and a residual degree 17 in t. They describe apparent roots by regularity of the solution and distinguish movement under ε from fixed physical locations. This is evidence of terminology and reuse, not a correction or an all-n proof.
3. **M · abstract/metadata only.** S. Maggio and Y. Sohnle, On canonical differential equations for Calabi-Yau multi-scale Feynman integrals, arXiv:2504.17757 v2, ab6e600ebb85e0f84f2354c7fdee2740d38e6459fe22b21ed8e9f9ac77d83a0b. Cached title and opening abstract, contents and keyword hits only. Located via V's bibliography. Scope includes unequal-mass sunrise and two-mass banana examples. No result imported. An additional cache lookup for LV [27], arXiv:1404.5069, missed. No fetch or reliance on that work.
4. **R · partial.** Authors' companion https://github.com/pierrevanhove/PicardFuchs via web.run file listing. Direct GET https://api.github.com/repos/pierrevanhove/PicardFuchs/commits/HEAD (metadata only, gh, 9357af6f706a7130ae4245ec0912691bebaf9a55327c2c51d606e476fc22d343). For each filename below direct GET with prefix https://raw.githubusercontent.com/pierrevanhove/PicardFuchs/d80c363a0c36d5da2924bb69c9417d6670dc734b/ . Same cache subdirectory as j. Zero-based notebook cells, stored outputs only, no execution.
   - n2 PF-2sunset.ipynb, cell headings and q[2] output cell 2 matching (4.21), 828826b4b70422a80a24ee69a65c1d39c59993fd3c03a80eb416fe1e748a34d8
   - n3 PF-3sunset.ipynb, beginnings of cells 0–9 and cells 1, 10–11 including displayed order 6 and degree 27, 68417e14132e50823b0865e50a8ee31573739cc7b8666ce296bec56c676b08c3
   - n4 PF-4sunset.ipynb, headings and five-mass link cell 7, 54daaf5c8e36de62f03ed4e92f7709a2ba0ff22bf4427f31e0a9a19436d78efa
   - PF3sunset-4mass-dert-Coefficients.txt, q0–q6 ends, starts, inverse-t terms, cae1ed5fbbece1ef6775f3fa175849305cd48b292e844c91b1bf43f8eebe2693
   - PF4sunset-5mass-dert-Num17172357-Coefficients.txt, q0–q12 starts and ends, q12 factor join, 3f0315a68a96607728fa02e8fd7d122330eafbd8d28dd64edfb65960049b73e6

### Search scope

Verbatim web.run search queries, short results. Counts are returned result blocks in the retained responses, including duplicates. Title and URL screen for the primary versions, author data, explicit corrections and direct sunset-order or apparent-root discussion. No reliance on unpromoted hits.

- 19 · `"Algorithms for minimal Picard-Fuchs operators of Feynman integrals" Lairez erratum correction journal` (two initial response-handling failures, same query retried)
- 19 · `"Lairez" "Vanhove" conjecture order banana sunset Picard Fuchs proof generic masses`
- 18 · `"Lairez" "apparent singularities" banana sunrise Picard Fuchs masses Vanhove`
- 18 · `"sunset" "Picard-Fuchs" "conjecture" Vanhove 2026 order banana Calabi Yau Doran all loop`
- 0 · `"s11005-023-01661-3" "Correction to" erratum Lairez Vanhove site:link.springer.com` (explicit empty search response)

Stopped at primary plus four comparators. Citation evidence is positive and selective. No citation graph enumeration, MathSciNet, zbMATH or Google Scholar coverage. No unpublished mathematics in searches.

## Mystery ledger · ej + tt

- Settled for interpretation by checking normalization, sign symmetry and the explicit small example. The sign count differs from the set size. Specialization can cause overlap. The displayed product need not by itself identify the analytic type of a point.
- The two degree discrepancies have plausible resolutions in R. A journal comparison or author confirmation is still needed for a textual correction. Generic multiplicities and disjointness require evidence on a primitive head and local solutions.
- For C1455 the remaining distinction is whether one period detects the full class. Require a matching scalar lower bound and certified upper bound before identifying the two minima. Nothing in this reading alone converts order into a minimum over arbitrary recurrence widths.
