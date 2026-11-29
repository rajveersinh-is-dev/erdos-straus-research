# Cycle 06 — blind adversarial review of Claim N

Run date: 2026-11-29 (UTC). Status: complete. Every objection and its outcome is
recorded below. No correctness objection was sustained; one point was accepted
as a limit of the finite computation alone, not as a defect of the proved claim.

## Protocol

A fresh `general` subagent was launched with **only** the claim statement, the
domain, and the two recorded exact-probe outputs (plus the independent-witness
summary). It was told not to read any local verification or proof file and not
to ask for the author's reasoning. This satisfies the blind-review rule.

Note on continuity: an earlier cycle-06 referee was launched in a prior run, but
its return was not present in `INDEX.md`, `RESEARCH_LOG.md` or the chat history
when this run resumed. Rather than attribute unverified objections to it, a new
blind reviewer was launched and its actual return is recorded here. Nothing is
recorded from the missing earlier return.

## Objections and outcomes

**1. Some domain point gives a non-integral or non-positive triple (small cases, a=1, collisions). — REBUTTED.**
Referee's derivation: with d = 4a−1 and n+a = jd (j a positive integer),
x = a·j, y = a·n, z = n·j, all positive integers. Boundary case (a,n)=(1,2)
gives (1,2,2) and 1+1/2+1/2 = 2 = 4/2. Referee scanned a=1..60, j=1..200
(12,000 domain points): 0 failures of integrality, positivity or identity.
Lab outcome: accepted as rebutted; matches the short proof in `VERIFICATION.md`.

**2. The identity may be false or a sampling artifact. — REBUTTED by scratch algebra.**
Referee recomputed from scratch:
1/x+1/y+1/z = d/(a(n+a)) + 1/(an) + d/(n(n+a))
= (dn + (n+a) + da)/(an(n+a)) = ((d+1)(n+a))/(an(n+a))
= (d+1)/(an) = 4a/(an) = 4/n.
Exact `Fraction` comparisons agreed on all 12,000 points. Lab outcome: accepted;
the lab independently re-derived the same simplification symbolically with
SymPy 1.14.0 (`simplify(...) = 0`) on 2026-11-29.

**3. x=y or x=z (or y=z) breaks the claim or implies an unstated distinctness requirement. — REBUTTED.**
Referee: x=y would force a = n(4a−2), impossible for a≥1, n≥2; x=z would force
d ∣ 2a with d > 2a; y=z occurs exactly when n = 2a(2a−1) (examples (1,2),
(2,12), (3,30)). The claim asserts positivity plus the identity only, no
ordering or distinctness. Lab outcome: accepted; identical to the note in
`VERIFICATION.md` lines 19–26.

**4. Finite probe bounds (20,000 + 2,000 + 81 samples) cannot justify a universal claim. — ACCEPTED as a limit; REBUTTED against the claim.**
Referee: the probes alone prove nothing universal, but the algebra in (2) is a
proof valid for every domain point; the predecode n = j(4a−1)−a, j≥1 does
parametrize genuine domain points with n ≥ 3a−1 ≥ 2, so no domain gap was
introduced by the cutoff. Lab outcome: recorded as an accepted limit of the
computation. The claim's universality rests on the proof, never on the probes;
`VERIFICATION.md` already states this explicitly.

**5. Quantifier/domain defect: divisibility sign, zero/negative divisor, empty domain, or equivalence error. — REBUTTED.**
Referee: d = 4a−1 ≥ 3 > 0 and n+a ≥ 3 > 0 for a≥1, n≥2, so j ≥ 1; every a≥1
has a nonempty domain (j=1 gives n=3a−1≥2); divisibility is used exactly once;
the equivalence 4/n = 1/x+1/y+1/z ⇔ 4xyz = n(xy+xz+yz) holds since all
quantities are positive. Lab outcome: accepted.

**6. Subsumed by a simpler known result / adds nothing / may be suspect. — REBUTTED as a correctness threat; novelty not assessed by the referee.**
Referee: the a=1 slice is the classical n ≡ 2 (mod 3) Erdős–Straus case; it
declined to fabricate a specific citation for the full family and noted that
being known bears on novelty, not truth. Lab outcome: accepted on correctness;
novelty is assessed separately in `VERIFICATION.md` as **none** — Claim N is the
c=1, d=1 specialization of the Blanco–Elsholtz parametrization on Erdős
Problems #242 (accessed 2026-11-29), with a=1 being Mordell's identity.

## Independent witness check

Referee confirmed the cycle-04 divisor solver's witness (253, 85100, 944524900)
for n=1009 satisfies 4xyz = n(xy+xz+yz) exactly. n=1009 is a genuine domain
point at a=3 (1009+3 = 1012 = 11·92), giving family triple (276, 3027, 92828).
Two different witnesses for one n are expected, not a failure.

## Verdict

No objection sustained against correctness. One accepted limit (finite probes
are not a proof) is already reflected in the claim's status. Claim N stands as
`mathematically verified / novelty none`; the Erdős–Straus conjecture itself
remains open. No peer review, formalization or publication was performed.
