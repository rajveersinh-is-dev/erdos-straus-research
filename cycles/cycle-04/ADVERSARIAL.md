# Cycle 04 — adversarial review (resolved in cycle 05)

Status: **completed** in cycle 05. A fresh subagent was given only the claim
(Erdős–Straus: for every integer n >= 2, positive integers x <= y <= z satisfy
4xyz = n(xy+xz+yz)), the domain [2,20000], and the recorded exact-probe output.
It did not see the verification code, the cycle-03 proof, or the cross-check
record. It independently brute-forced ordered triples for n=2..200 with exact
integer/`Fraction` arithmetic and found solutions for every n in that range.

## Objections and outcomes

1. **Equation form mistranslated — REBUTTED.** Dividing by nxyz gives
   4/n = 1/z + 1/y + 1/x, the same equation. The referee's own brute force
   used `4xyz == n(xy+xz+yz)` and confirmed it for every triple found.
2. **Exception among small n — REBUTTED.** Exact ordered solutions exist for
   n=2..10, e.g. `2:(1,2,2)`, `3:(1,4,12)`, `5:(2,4,20)`, `10:(3,16,240)`;
   the referee also found solutions through n=200. Consistent with our output.
3. **Off-by-one / missing n — REBUTTED.** [2,20000] step 1 has 19999 values,
   matching `tested = 19999`, `passed + failed = 19999`, `first_failures = []`.
   n=1 is correctly outside the claim.
4. **x<=y<=z hides solutions — REBUTTED.** The equation is symmetric, so any
   positive solution sorts into an ordered one. The referee enforced ordering
   and still found solutions throughout.
5. **Predicate unaudited, false-positive risk — SUSTAINED on blind information,
   then REBUTTED with the recorded artifacts.** From the output alone one
   cannot rule out a divisor test that returns true without a real triple.
   The audit answer is in this cycle's own files:
   `scripts/es_independent_predicate.py` ends every candidate with the exact
   check `4*x*y*z == n*(x*y+x*z+y*z)` before returning true, and
   `crosscheck_output.json` records 0 disagreements and **0 invalid witnesses**
   against the independent cycle-01 algorithm on n=2..5000. So the false-positive
   risk is checked, not merely assumed. The blind objection is correct about
   what output-only evidence can prove; it is resolved by the retained code and
   cross-check, not by the output line.
6. **Finite check uninformative for the general conjecture — SUSTAINED
   (accepted).** Elementary constructions already cover even n (for n=2m,
   `(m,2m,2m)` works) and multiples of 3; scaling a solution for a divisor p
   of n gives one for n, so composite n add nothing beyond primes; and the
   literature verifies far beyond 20000. This matches our own honest limit:
   the check is finite evidence for reproducibility, not evidence for the
   general conjecture. **Correction to the referee's text:** the listed triple
   `(m,2m,2m)` for n=3m is not a solution (16m^3 vs 24m^3); `(m,6m,6m)` is.
   The objection's substance stands; that one displayed witness does not.
7. **Arbitrary cutoff at 20000 — SUSTAINED (minor, accepted).** No structural
   boundary at 20000; it is a sample size. Chosen for cheap reproducibility,
   as stated in `VERIFICATION.md`. It cannot support "every n >= 2".

## Verdict

The recorded check is internally consistent and agrees with independent
computation for n <= 200. Trustworthy as finite evidence, conditional on the
retained code and cross-check for soundness; uninformative as evidence for the
general conjecture. No claim was promoted beyond `verified finite range`.
