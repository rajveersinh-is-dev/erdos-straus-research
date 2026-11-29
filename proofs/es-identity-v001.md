# Proof attempt v001 — Erdős–Straus identity search

Date: 2026-11-28. Status: `proof incomplete`. No novelty claimed. No theorem claimed.

## Target

Erdős–Straus: for every integer n ≥ 2 there are positive integers x,y,z with

    4xyz = n(xy + xz + yz).

## Attempt A — parametric identity family

Family tried:

    4/n = 1/n + 1/((n+u)/v) + 1/(w*n*(n+u)/v)

with u ∈ [1,6], v,w ∈ [1,12], checked exactly for n ≤ 600. Only (u,v,w)=(1,3,1) produced a family, which is the known identity for n ≡ 2 (mod 3):

    4/n = 1/n + 1/((n+1)/3) + 1/(n(n+1)/3).

**Outcome: failed.** No new identity. The parameter box was too small and the family too restrictive; this is not evidence against other families.

## Attempt B — greedy first denominator

Conjecture tested: for every n ≡ 1 (mod 4), x=(n+3)/4 admits integers y,z completing a 3-term representation.

**Outcome: refuted.** Counterexamples in [5,2000]: 49, 73, 169, 193, 241, 313, 361, 409, 433, 553, ... (31 total). Finite computation only; no infinite family asserted.

## Facts established exactly (computationally, finite range)

- All n in [2,2000] admit a solution; see `../cycles/cycle-01/EXPLORATION_LOG.md`.
- Identities for n ≡ 3 (mod 4), n ≡ 2 (mod 3), and n ≡ 4 (mod 6) verify exactly by expansion. The n ≡ 4 (mod 6) family is derivable but is subsumed by the trivial even-n reduction; **not novel**.
- Distinct-solution counts for n=3..19 agree with published OEIS A073101 values.

## What would count as a real result here

1. An explicit identity with integrality conditions, proved by expansion, covering a residue class not covered by the 2024–2026 families listed in `../knowledge/SOURCES.md`, with novelty checked against those preprints.
2. Or a reproducible, independently reimplemented exact computation extending the verified bound, with open code and certificates for the exceptional classes.

## Known obstruction to keep in view

Mordell (1967): an identity of the form "solution for all n ≡ r (mod p)" can exist only if r is a quadratic non-residue mod p. A complete covering system of such identities therefore cannot exist. Any claim of a complete covering must be rejected.

Next version: `es-identity-v002.md`, after independent verification and the preprint novelty check.
