# Cycle 05 — explicit identity for n = 2m with m odd

Run date: 2026-11-29 (UTC). Status: `mathematically verified / novelty unresolved`
for the lemma L below (complete short proof + exact finite check), but
`novelty: none` after literature reassessment. The Erdős–Straus conjecture itself
remains open. No universal theorem about all n, no publication, no submission.

## Claim L (proved)

Let m >= 1 be odd and n = 2m. Define

    x = (m+1)/2,   t = m(m+1)/2,   y = t+1,   z = t(t+1).

Then x, y, z are positive integers with x <= y <= z and

    4/n = 1/x + 1/y + 1/z     (equivalently 4xyz = n(xy+xz+yz)).

### Short proof

- m odd implies m+1 even, so x = (m+1)/2 is a positive integer; t = m(m+1)/2
  is a positive integer; y = t+1, z = t(t+1) are positive integers.
- Ordering: t = m(m+1)/2 >= (m+1)/2 = x for m >= 1, so y = t+1 > x and
  z = t(t+1) >= t+1 = y. For m = 1 this gives (x,y,z) = (1,2,2), allowed
  because x <= y <= z is non-strict. For m > 1, x < y < z.
- Identity: 1/x = 2/(m+1) and 1/t = 2/(m(m+1)), so
      1/x + 1/t = 2/(m+1) + 2/(m(m+1)) = 2(m+1)/(m(m+1)) = 2/m = 4/n.
  And 1/(t+1) + 1/(t(t+1)) = (t+1)/(t(t+1)) = 1/t.
  Combining gives 1/x + 1/y + 1/z = 1/x + 1/t = 4/n. QED.

This covers exactly the part left open by cycle-03's Claim E: n = 2m with
m == 1 (mod 4) has v2(n) = 1 and odd part == 1 (mod 4), so Claim E's condition
does not apply, while Claim L does. Together the two families are complementary
on that subcase.

## Domain and exact check

Predicate `es_v2_one_identity(m)` in `scripts/es_v2_one_predicate.py`: given odd
m >= 1 it constructs x, y, z as above and checks the integer identity
`4*x*y*z == n*(x*y + x*z + y*z)` plus x <= y <= z, using Python `int` only.
No floating point in the decision path.

Command:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/es_v2_one_predicate.py es_v2_one_identity 1 9999 --step 2

Domain: odd m in [1, 9999], step 2 -> 5000 values, i.e. n = 2m in
[2, 19998] with v2(n) = 1. Bound chosen to match the order of the cycle-04
bound at negligible cost; it is finite evidence only, not a universal check.
m < 1 and even m are outside the lemma's domain and are not claimed.

Full output `exact_probe_output.json`:

    {"end": 9999, "failed": 0, "first_failures": [], "passed": 5000,
     "predicate": "es_v2_one_identity", "start": 1, "step": 2, "tested": 5000}

Zero failures, no exceptions. Environment `VERIFICATION_ENV.txt`: Python
3.14.6; sympy 1.14.0 installed but not used by this predicate.

## Literature reassessment and novelty

Fetched Wikipedia "Erdős–Straus conjecture" (accessed 2026-11-29):
https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Straus_conjecture

- The page states the greedy algorithm gives an expansion in three or fewer
  terms whenever n is not 1 mod 4. Since n = 2m is 2 mod 4, Claim L's family
  is already covered classically. The construction here is exactly the greedy
  two-term expansion 2/m = 1/((m+1)/2) + 1/(m(m+1)/2), followed by the standard
  split 1/t = 1/(t+1) + 1/(t(t+1)) used for duplicate/even denominators.
- Novelty classification: none. Claim L is correct, short and self-contained,
  but known.
- The same page says computer verification reaches n <= 10^17, while the
  cycle-03 record attributes verification to 10^18 to Erdős Problems #242
  (accessed 2026-11-28). Both are reported as source-specific; this lab did
  not independently verify either bound. Our 5000-value check is far below
  both and exists only for cheap reproducibility.
- The page notes that for n >= 3 a non-distinct solution can be converted to
  a distinct one, and that for n = 2 the only solutions have a repeated
  denominator; Claim L's m = 1 case (1,2,2) is consistent with that.

## Adversarial review

Two blind reviews were launched with claim + domain + recorded output only,
no access to the proof above: one for Claim L (cycle 05) and one to close the
still-pending cycle-04 review. Outcomes are recorded in `ADVERSARIAL.md` and,
for cycle 04, in `cycles/cycle-04/ADVERSARIAL.md` with a pointer here.

## Honest limits

- The finite check supports Claim L; the proof, not the check, establishes it
  for all odd m. The conjecture for all n >= 2 is untouched and open.
- No formalisation, peer review, submission, preprint or public release.
- Giuga was not advanced: no small doable sub-result identified this cycle.
