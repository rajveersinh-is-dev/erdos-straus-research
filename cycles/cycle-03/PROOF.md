# Cycle 03 — proof of Claim P (self-contained)

Status: proof complete for Claim P. This is not a proof of the Erdős–Straus conjecture; S is a density-1/2 subset.

## Theorem

For every n >= 2 whose odd part q satisfies q ≡ 3 (mod 4), the triple

    x = 2^a * A,  y = 2^a * (q*A + 1),  z = 2^a * q*A*(q*A + 1),

where a = v2(n), q = n/2^a and A = (q+1)/4, consists of positive integers and satisfies 4/n = 1/x + 1/y + 1/z.

## Proof

Write n = 2^a q with q odd. Since q ≡ 3 (mod 4), q = 4t + 3 for an integer t >= 0, so A = (q+1)/4 = t + 1 is a positive integer.

Step 1 (two-term reduction). Compute

    1/A + 1/(q*A) = (q + 1)/(q*A) = (4A)/(q*A) = 4/q.

Step 2 (splitting). For any positive integer k,

    1/(k+1) + 1/(k*(k+1)) = (k + 1)/(k*(k+1)) = 1/k.

Apply with k = q*A:

    1/(q*A) = 1/(q*A + 1) + 1/(q*A*(q*A + 1)).

Combining Steps 1 and 2,

    4/q = 1/A + 1/(q*A + 1) + 1/(q*A*(q*A + 1)).

Step 3 (dyadic scaling). Multiply by 1/2^a and use n = 2^a q:

    4/n = 1/(2^a A) + 1/(2^a (q*A + 1)) + 1/(2^a q*A*(q*A + 1)).

All three denominators are products of positive integers, hence positive integers.

Distinctness (required by the formal statement of Erdős Problem #242): q >= 3 and A >= 1 give q*A + 1 >= 3A + 1 > A, so x < y; and z = (q*A)*y > y since q*A >= 3. Hence 1 <= x < y < z. QED.

## Corollary (density)

S = {n >= 2 : odd part ≡ 3 mod 4} has natural density 1/2. For each a >= 0 the integers with v2(n) = a and odd part q ≡ 3 mod 4, q <= N/2^a, number floor((floor(N/2^a)+1)/4) = N/2^{a+2} + O(1). Summing over a = 0, ..., floor(log2 N) gives |S ∩ [2,N]| = N/2 + O(log N). At N = 20000 the exact count is 9997, matching the exact sum of the floor formula.

## Novelty assessment

The identity for q ≡ 3 (mod 4) is classical (already recorded in cycle-01 as a known identity). Multiplication by 2^a is elementary. Claim P is correct but NOT novel; it is a verified write-up, not a new result. The Erdős–Straus conjecture remains open.
