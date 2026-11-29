# Cycle 04 — adversarial review addendum

Status: recorded late, 2026-11-29. This is the outcome of the cycle-04 blind
reviewer whose result arrived after `ADVERSARIAL.md` had been completed by a
later cycle. It is an addendum, not a replacement: the existing review record
is left intact. The reviewer saw only the claim, the domain [2,20000] and the
recorded exact-probe output; no verification code, primary reasoning, or
cycle-03 proof.

## Objections and outcomes

| Objection | Outcome |
|---|---|
| Finite check over [2,20000] used as a universal proof | **Sustained** — already conceded; status stays `verified finite range`. |
| Identity B's stated triple `(n, (n+1)/3, n(n+1)/3)` violates x <= y <= z | **Sustained** — `(n+1)/3 < n` for every n >= 2. Arithmetic is exact; the correctly ordered triple is `((n+1)/3, n, n(n+1)/3)`. Correction appended to `VERIFICATION.md`. |
| Divisor completeness and two-algorithm agreement unauditable from output alone | **Sustained as blind-information uncertainty**; resolved on inspection: `scripts/es_independent_predicate.py` builds divisors of b² exactly by doubling exponents from `factorint(b)`, which is what `(a·y−b)(a·z−b)=b²` requires. Both algorithms share the necessary bound n/4 < x <= 3n/4, independently confirmed by the reviewer. |
| Strict `x < 3n/4` would miss valid `x = 3n/4` cases | **Withdrawn as an actual failure** — the code uses an inclusive upper range. Sustained only as a latent hazard; the reviewer notes an alternative triple exists for n ≡ 0 mod 4 in any case. |
| Missing cases, bad bounds, inconsistent counts | **Withdrawn** — bound is necessary in form, n=1 correctly excluded, 19999 = 20000−2+1. |
| Arithmetic errors in identities A and B | **Withdrawn** — exact checks at n=7 and n=5 passed, and the general algebra for B was confirmed. |
| Novelty for n ≡ 2 (mod 3) and n ≡ 3 (mod 4) | **Sustained** — classical (Mordell 1967, Erdős 1950, as cited by the reviewer through Wikipedia; primary books not read by either party). No novelty claim made. |

## Independent check reported by the reviewer

Its own exact implementation (prime reduction, greedy, b²-divisor search)
found zero failures over all 2262 primes <= 20000. Reported by the reviewer;
not re-run by the lab.

## Net effect

No promoted claim, no new identity, no theorem, no novelty. Conjecture stays
open. This addendum adds one genuine correction (identity B ordering) to the
existing record and does not change any stored exact-probe output: the
predicate compares exact rationals and does not depend on triple ordering.
