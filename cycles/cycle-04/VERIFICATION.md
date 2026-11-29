# Cycle 04 — independent verifier check

Run date: 2026-11-29 (UTC). Status: `verified finite range` only. No new
identity, no theorem, no universal proof, no novelty claim, no publication.

This cycle verifies the *checking method*, not a new mathematical claim. It
overlaps cycle 03 on the same candidate and the same order of bound; its only
new content is a genuinely different algorithm and a cross-check between the
two implementations.

## Claim and domain

P(n): for an integer n >= 2 there exist positive integers x <= y <= z with

    4xyz = n(xy + xz + yz)     (equivalently 4/n = 1/x + 1/y + 1/z).

Domain checked: every integer n in [2, 20000], step 1 (19,999 values). The
bound was fixed before running, is a modest extension of the cycle-01 bound
2000, and is small enough for a standard laptop (about 4 seconds). n < 2 is
outside the conjecture's domain and is not claimed.

All decision arithmetic uses Python `int` and sympy exact integers; no
floating point. Environment: `VERIFICATION_ENV.txt` — Python 3.14.6,
sympy 1.14.0.

## Independent algorithm

Cycle 01's `scripts/es_explore.py` loops over y in a bounded interval and
tests divisibility. The new `scripts/es_independent_predicate.py` fixes x,
reduces 4/n - 1/x = a/b, then uses

    (a*y - b)(a*z - b) = b^2

and enumerates divisors of b^2 built exactly from `factorint(b)`, retaining
d <= b so that y <= z. Every returned witness is re-checked against the
original equation before acceptance. This is a separate algorithm, not a
re-run of the earlier code.

Command:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/es_independent_predicate.py has_solution_divisor 2 20000

Full output `exact_probe_output.json`:
`{"end": 20000, "failed": 0, "first_failures": [], "passed": 19999,
"predicate": "has_solution_divisor", "start": 2, "step": 1, "tested": 19999}`.
Zero failures.

## Two classical residue families (correctness only)

Predicates in `scripts/es_residue_family_predicates.py`, same probe.

- n ≡ 3 (mod 4): `(2a, 2a, b)`, a=(n+1)/4, b=n(n+1)/4.
  `exact_probe.py scripts/es_residue_family_predicates.py identity_3_mod_4 3 19999 --step 4`
  Output `identity_3_mod_4_output.json`: tested 5000, passed 5000, failed 0.
- n ≡ 2 (mod 3): `(n, (n+1)/3, n(n+1)/3)`.
  `exact_probe.py scripts/es_residue_family_predicates.py identity_2_mod_3 2 20000 --step 3`
  Output `identity_2_mod_3_output.json`: tested 6667, passed 6667, failed 0.

Both families are known; these checks only confirm the implementation.

## Cross-check of the two algorithms

`python scripts/es_crosscheck.py 5000` — output `crosscheck_output.json`:
0 disagreements and 0 invalid witnesses over n=2..5000.

## Adversarial review

A fresh adversarial subagent was given only the claim, the domain [2,20000]
and the recorded output — not this reasoning or the cycle-03 proof. Its
objections and outcomes are in `ADVERSARIAL.md`.

## Honest limits

- Finite exact checks over a bounded range are evidence, never a universal
  proof. Nothing here establishes Erdős–Straus for all n.
- Literature already verifies the conjecture far beyond 20000 (cycle-03
  record: to 10^18). This bound is chosen for cheap reproducibility, not for
  novelty.
- No new identity found. No formalisation, peer review, submission, preprint
  or public release.
- Inherited failed checks remain on record in `proofs/es-identity-v001.md`.

## Post-review correction (2026-11-29)

A late blind reviewer objected that the identity-B triple as written above,
`(n, (n+1)/3, n(n+1)/3)`, is not in the claimed order x <= y <= z, since
`(n+1)/3 < n` for every n >= 2. The objection is sustained against the
*statement*: the correctly ordered triple is
`((n+1)/3, n, n(n+1)/3)`. The arithmetic and all stored exact-probe outputs
are unaffected — the predicate compares exact rationals and does not require
ordering. See `ADVERSARIAL_ADDENDUM.md` for the full objection record.
