# Literature source log

All pages fetched 2026-11-28. Status claims below are reported as the sources state them; this lab has not independently verified the proof claims of 2026. Web search provider was unavailable (HTTP 402), so direct page fetches were used.

| Source | URL | Claims used |
|---|---|---|
| Erdős–Straus conjecture (Wikipedia, rev 1383447838) | https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Straus_conjecture | Open since 1948; verified to n ≤ 10^17 (Salez 2014, arXiv:1406.6307); reduction to prime n; Mordell (1967) identity obstruction for quadratic residues mod p; uncovered residues 1,121,169,289,361,529 mod 840; smallest uncovered prime 1009; density-zero potential counterexamples (Webb, Vaughan, Li, Yang, Elsholtz); Elsholtz–Tao (2013, arXiv:1107.1010) polylog average solution count; Bright–Loughran (2020, arXiv:1908.02526) no Brauer–Manin obstruction; solution counts OEIS A073101 |
| Perfect number / odd perfect numbers (Wikipedia, rev 1387496646) | https://en.wikipedia.org/wiki/Perfect_number | No odd perfect number known; N > 10^1500 (Ochem–Rao 2012); ≥10 distinct primes, ≥101 prime factors (Ochem–Rao; Nielsen 2015); Euler form q^a p1^(2e1)... |
| P versus NP problem (Wikipedia) | https://en.wikipedia.org/wiki/P_versus_NP_problem | Open; relativization, natural proofs, algebrization barriers; Woeginger list of 116 claimed proofs |
| Riemann hypothesis (Wikipedia) | https://en.wikipedia.org/wiki/Riemann_hypothesis | Nov 2026 claimed proof by Alpöge using Claude, Lean formalization endorsed by Lean FRO/Mathlib per page, but "not yet fully understood by mathematicians"; OpenAI quasi-RH claims Oct 2026. Treated here as UNVERIFIED CLAIM. |
| Navier–Stokes existence and smoothness (Wikipedia, rev 1388428099) | https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_existence_and_smoothness | Sept 2026 OpenAI forced blowup claim with Lean formalization; Oct 2026 arXiv paper disputes semantic fidelity; priority dispute with Alpöge/Buckmaster; Nov 2026 unforced blowup claim unconfirmed. Treated as UNVERIFIED CLAIM. |
| Hodge conjecture (Wikipedia, rev 1379614991) | https://en.wikipedia.org/wiki/Hodge_conjecture | Open; true for dim ≤ 3 and (1,1)-classes; counterexamples to integral and Kähler variants; generalized (coniveau) version open |
| Birch and Swinnerton-Dyer conjecture (Wikipedia, rev 1385948900) | https://en.wikipedia.org/wiki/Birch_and_Swinnerton-Dyer_conjecture | Open; rank 0 and rank 1 cases proven (Coates–Wiles, Gross–Zagier, Kolyvagin); positive proportion of curves rank 0 (Bhargava–Shankar et al.) |
| Collatz conjecture (Wikipedia, rev 1388222093) | https://en.wikipedia.org/wiki/Collatz_conjecture | Open; verified to 2.36×10^21 (Barina 2025); Tao 2022 almost-all almost-bounded orbits; no k-cycle for k ≤ 91 (Hercher 2023 + corrigendum 2026); generalized problem undecidable (Conway, Kurtz–Simon) |
| Twin prime (Wikipedia, rev 1383453042) | https://en.wikipedia.org/wiki/Twin_prime | Open; bounded gaps ≤ 246 (Zhang 2013, Maynard, Polymath); Brun's theorem; Hardy–Littlewood conjecture |
| Giuga number (Wikipedia, rev 1378676030) | https://en.wikipedia.org/wiki/Giuga_number | Open: infinitude of Giuga numbers; odd Giuga number (would need ≥14 primes); Giuga ∩ Carmichael unknown; 13 known, list complete to 12th term and ≤8 prime factors; Borwein et al. 1996 on Giuga's conjecture |

## Independent novelty audit (completed 2026-11-28)

A separate agent fetched primary arXiv abstracts and reported the following. These are authors' abstract claims, not independently verified proofs.

| Source | URL | Claim |
|---|---|---|
| Salez 2014 | https://arxiv.org/abs/1406.6307 | Verification to 10^17; seven modular equations, three new |
| Mihnea–Bogdan | https://arxiv.org/abs/2509.00128 | Claims verification to 10^18 and solution-count evaluation (supersedes 10^17) |
| Erdős problems database, problem 242 | https://www.erdosproblems.com/242 | Cites verification to 10^18; records Terzi's 198 bad classes mod 120120 |
| Elsholtz–Tao | https://arxiv.org/abs/1107.1010 | Σ_{p≤N} f(p) = Θ(N log² N) up to log log factor; f(p) ≪ p^{3/5+o(1)} |
| Elsholtz–Planitzer | https://arxiv.org/abs/1805.02945 | O_ε(n^{3/5+ε}) for fixed numerator |
| Bright–Loughran | https://arxiv.org/html/1908.02526v2 | No Brauer–Manin obstruction to existence; BM obstruction to strong approximation |
| Trybushnyi (Nov 2026) | https://arxiv.org/abs/2611.14167 | Claims improved exceptional-set bound with Lean 4 formalization |
| Post-2014 identity preprints | https://arxiv.org/abs/2404.01508, https://arxiv.org/abs/2605.23601, https://arxiv.org/abs/2609.29250, https://arxiv.org/abs/2508.07383, https://arxiv.org/abs/2608.24035 | Claim complete congruence system; 28 tame and 34 wild solution families; four families covering 4q+1 to 10^9; sieve-dimension improvements |

Failed fetch in audit: arXiv author page https://arxiv.org/a/elsholtz_c_1.html (404).

## Corrections to the Wikipedia-derived claims

- Verification bound 10^17 is stale; 10^18 is claimed in arXiv:2509.00128.
- Uncovered residues mod 840 are Mordell's list, not the current best; Terzi's 198 classes mod 120120 supersede it.
- "No modular-identity progress" is wrong: several preprints claim new families, so a bare new identity is weakly novel at best.

## Integrity note

Wikipedia is a secondary source. arXiv claims above are authors' abstracts, checked for text but not for proof correctness or publication. No claim in this log is called peer-reviewed, accepted, or verified by this lab.
