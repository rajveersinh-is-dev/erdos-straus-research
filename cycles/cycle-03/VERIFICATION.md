# Cycle 03 - exact verification record

Run date: 2026-11-28 (UTC). Artifacts: scripts/es_identity_predicates.py, cycles/cycle-03/CLAIM.md.

## Command (verbatim)

    python .agents/skills/exact-verification/scripts/exact_probe.py scripts/es_identity_predicates.py es_identity_check 2 20000

## Full output (verbatim)

    {"end": 20000, "failed": 0, "first_failures": [], "passed": 19999, "predicate": "es_identity_check", "start": 2, "step": 1, "tested": 19999}

Process exit status: 0.

## Environment / library versions

- Python 3.14.6 (CPython).
- fractions.Fraction from the standard library (exact rationals; no floating point in the decision path).
- SymPy 1.14.0 installed but not used in the decision path.
- Predicate file imports only fractions; the probe imports only that local file.

## Domain and what was actually checked

- Domain tested: every integer n from 2 to 20000 inclusive, step 1 (19,999 values, no sampling).
- Decision path: on n in S (odd part = 3 mod 4), the predicate builds the explicit triple and compares Fraction(1,x)+Fraction(1,y)+Fraction(1,z) to Fraction(4,n) exactly. On n outside S it returns True with detail "vacuous: odd part not 3 mod 4".
- Count of n in [2,20000] lying in S: 9997. First covered values: 3, 6, 7, 11, 12, 14, 15, 19, 22, 23, 24, 27.
- Positivity check: all triples for n in S have three positive integer denominators (verified exactly).
- Density cross-check: sum over a>=0 of floor((floor(20000/2^a)+1)/4) = 9997, matching the enumerated count.

## Exceptions

None. failed: 0, first_failures: [].

## Interpretation

This is an exact finite check of Claim P on [2,20000]. It does not decide the Erdos-Straus conjecture. The universal claim for all n in S rests on the proof in PROOF.md, not on this finite sweep. No claim was promoted on the finite check alone.

## Adversarial review

See ADVERSARIAL.md. A fresh subagent received only the claim, the domain and the recorded output above, with no access to PROOF.md or the primary reasoning. It returned six objections; two were sustained against overstatement (necessity and novelty), four rebutted. The necessity objection produced Claim E, checked separately below.

## Claim E verification (adversarial follow-up)

Command: python .agents/skills/exact-verification/scripts/exact_probe.py scripts/es_integrality_predicates.py integrality_characterization 2 50000

Output: {"end": 50000, "failed": 0, "first_failures": [], "passed": 49999, "predicate": "integrality_characterization", "start": 2, "step": 1, "tested": 49999} (exit 0). Domain: all n in [2,50000], step 1; environment as above. Claim E: the explicit triple is integral iff odd part = 3 mod 4 or v2(n) >= 2. Proof and objection outcome in ADVERSARIAL.md. Novelty none; finite check does not prove the universal statement.
