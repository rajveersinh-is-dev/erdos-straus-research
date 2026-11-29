"""Cycle 05 exact predicate: explicit identity for n = 2m with m odd.

Lemma L(n): if n = 2m with m odd (m >= 1), set
    x = (m+1)/2,  t = m(m+1)/2,  y = t+1,  z = t(t+1).
Then 4/n = 1/x + 1/y + 1/z with positive integers x <= y <= z.

This family is exactly the part not covered by cycle-03's Claim E
(v2(n) = 1 and odd part = m == 1 mod 4). Only int arithmetic is used;
no floating point in the decision path.

Domain of the predicate as called by exact_probe.py: m odd, m >= 1.
The caller probes m = 1, 3, 5, ... (--step 2 starting at 1), so n = 2m
ranges over 2, 6, 10, ... .

Usage:
    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/es_v2_one_predicate.py es_v2_one_identity 1 9999 --step 2
"""


def es_v2_one_identity(m):
    if m < 1 or m % 2 == 0:
        return (False, "domain: m odd >= 1")
    x = (m + 1) // 2
    t = m * (m + 1) // 2
    y = t + 1
    z = t * (t + 1)
    if x <= 0 or y <= 0 or z <= 0:
        return (False, "nonpositive denominator")
    if not (x <= y <= z):
        return (False, "denominators not sorted")
    n = 2 * m
    if 4 * x * y * z == n * (x * y + x * z + y * z):
        return (True, f"x={x},y={y},z={z}")
    return (False, "identity failed")


if __name__ == "__main__":
    for m in (1, 3, 5, 7, 9, 11):
        print(m, es_v2_one_identity(m))
