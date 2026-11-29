# Cycle 03 — claim and domain

## Claim P (proved, finite instance checked)

Let n >= 2 and let q = n / 2^v2(n) be its odd part. If q ≡ 3 (mod 4), then

    4/n = 1/x + 1/y + 1/z

with positive integers

    a = v2(n),  s = 2^a,  A = (q+1)/4,
    x = s*A,
    y = s*(q*A + 1),
    z = s*q*A*(q*A + 1).

The identity holds for every n in the infinite set S = {n >= 2 : odd part of n ≡ 3 mod 4}.
The exact probe checks the finite instance n in [2, 20000].

## Domain justification

- Start 2: the conjecture is stated for n >= 2; n = 1 is outside its scope.
- End 20000: small enough for exact Fraction arithmetic with a full sweep (no sampling, step 1), large enough to exercise many coprime residue patterns and all dyadic valuations a = 0..14 within the bound. It is a finite check, not a universal proof.
- Step 1: every integer in the interval is tested; nothing is skipped.
- Covered domain: n whose odd part is 3 mod 4. Outside S the predicate returns True with a "vacuous" detail; S is counted separately (9997 elements in [2,20000]). The predicate never decides the conjecture outside S.

## Related lemma (used in the proof)

Scaling lemma: if 4/p = 1/x+1/y+1/z with positive integers, then for every m >= 1,
4/(m*p) = 1/(m*x)+1/(m*y)+1/(m*z). The proof uses only m = 2^a.

## Mordell consistency

S is a union of dyadic-scaled classes, not a single residue class r mod p; the Mordell obstruction (an identity covering all n ≡ r mod p requires r to be a quadratic non-residue mod p) does not apply to S as a whole. No covering-system claim is made.
