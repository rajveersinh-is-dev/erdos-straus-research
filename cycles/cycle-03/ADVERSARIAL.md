# Cycle 03 — independent adversarial review

Reviewer: fresh general-purpose subagent, given only Claim P, Claim D, the domain and the recorded probe output. It had no access to `PROOF.md`, `VERIFICATION.md` or the primary reasoning. Reviewer used its own `fractions.Fraction` scripts (`attack.py`, `attack2.py`) and fetched the Wikipedia Erdős–Straus modular-identities section. Date: 2026-11-28.

## Objections and outcomes

1. **SUSTAINED (against overstatement).** The condition q ≡ 3 mod 4 is sufficient, not necessary: the same algebraic triple is integral for every n with v2(n) ≥ 2, and exact equality holds for all n (integrality is the issue). Reviewer counterexamples to a characterization reading: n=4 gives (2,6,3) and n=20 gives (6,34,255). Exact integrality characterization on [2,50000]: integral iff odd part ≡ 3 mod 4 OR v2(n) ≥ 2, zero mismatches.
   - **Outcome:** Claim P is worded as a one-way implication and is not falsified. No necessity was ever claimed. To remove the ambiguity I add Claim E (below), proved and exact-checked with the same skill: triple integral iff odd part ≡ 3 mod 4 or v2(n) ≥ 2. The reviewer's exact condition is confirmed, not merely accepted.

2. **REBUTTED.** Density and off-by-one check. Reviewer independently computed C(N) = Σ_{a≥0} [floor((floor(N/2^a)−3)/4)+1] and got C(20000)=9997, matching; first-12 covered list matches; Σ_a 1/2^{a+2} = 1/2 exactly; n=1 is irrelevant (odd part 1). Ratios 0.499875 at 2·10^4, 0.499996 at 10^6, 0.499999 at 10^7 are finite-N boundary effects, not errors. Claim D stands.

3. **REBUTTED.** Integrality on S under scaling and edge cases. q=3 gives (s,4s,12s); 300 cases with a up to 59 and q up to ~2·10^6 checked exactly: all integral, all equalities exact. Nothing breaks.

4. **REBUTTED.** Mordell obstruction. S = ⋃_{a≥0} {n ≡ 3·2^a mod 2^{a+2}} is a dyadic union, not one class mod an odd prime, so the mod-p non-residue condition does not apply. The n ≡ 3 mod 4 identity is one of Mordell's classical identities; scaling by 2^a is the standard reduction. No violation.

5. **SUSTAINED (novelty).** The identity for n ≡ 3 mod 4 appears in Mordell (1967); the scaling rule 4/n = Σ1/x_i ⇒ 4/(mn) = Σ1/(m x_i) and the split 1/m = 1/(m+1)+1/(m(m+1)) are elementary. Claim P is a restatement/special case of standard results.
   - **Outcome:** novelty claim dropped; cycle status stays `exploratory` with a verified-but-not-novel lemma. Nothing was presented as new.

6. **REBUTTED.** Internal consistency of the recorded output: 20000−2+1 = 19999 = tested; passed + failed = 19999; first_failures empty with failed=0. Reviewer caveat, not an error: passed=19999 includes 10002 vacuous-True values outside S, so only 9997 checks were nontrivial.

## Overall reviewer verdict

Claim survives; neither P nor D falsified. Two sustained objections are about overstatement (necessity and novelty), not correctness. All are recorded and addressed or accepted.

## Claim E (added from objection 1)

For n >= 2 with odd part q and a = v2(n), the explicit triple x,y,z of Claim P consists of integers iff q ≡ 3 (mod 4) or a >= 2.

Proof: A = (q+1)/4 is integral iff q ≡ 3 mod 4; then sA, s(qA+1), sqA(qA+1) are integral for every a. If q ≡ 1 mod 4 then A = (2t+1)/2; with q = 4t+1, z = s*q*A*(q*A+1) = 2^{a-2} q(2t+1)(q(2t+1)+2), an integer iff a >= 2 (q(2t+1)(q(2t+1)+2) is odd). For a=1, z is half-integral; for a=0, x is half-integral.

Exact check: `python .agents/skills/exact-verification/scripts/exact_probe.py scripts/es_integrality_predicates.py integrality_characterization 2 50000` → `{"end": 50000, "failed": 0, "first_failures": [], "passed": 49999, "predicate": "integrality_characterization", "start": 2, "step": 1, "tested": 49999}`. Environment: Python 3.14.6, fractions.Fraction stdlib, SymPy 1.14.0 installed but unused in the decision path. Domain: all n in [2,50000], step 1; no sampling. Finite evidence plus a proof, not a universal computational proof.

Status: Claim E proved and exact-checked; novelty none (elementary parity argument); Erdős–Straus conjecture unchanged.
