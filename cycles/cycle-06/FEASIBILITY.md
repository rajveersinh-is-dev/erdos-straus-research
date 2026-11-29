# Cycle 06 — candidate ranking and feasibility decisions

Date: 2026-11-29. Status: lab feasibility judgment, not a literature result.

Ranking inherited from `cycles/cycle-02/FEASIBILITY_LEDGER.md`, unchanged by
this cycle's discovery work:

1. **Erdős–Straus conjecture — KEEP (primary), ADVANCED.** A single
   parametrized family (Claim N) was proved by polynomial expansion and
   exact-checked at small cost. Fits the policy: short self-contained proof,
   small finite computation, standard methods.
2. **Giuga numbers / Agoh–Giuga — KEEP (secondary), NOT ADVANCED.** No small
   doable sub-result was identified this cycle. No search or proof attempt
   was made; recorded as a skip, not a failure.

Dropped at cycle 02 on feasibility grounds, re-confirmed dropped here without
re-evaluation (full reasons in the ledger named above): Collatz (verification
to 2.36×10^21; needs analytic arguments), odd perfect numbers (deep divisor
theory, N > 10^1500), twin primes (sieve infrastructure), Birch and
Swinnerton-Dyer (L-functions, Iwasawa theory), P versus NP (three barriers,
large formalizations), Hodge (deep algebraic geometry), Riemann hypothesis
(Langlands-scale mathematics plus large Lean formalization), Navier–Stokes
(PDE blowup with disputed formalization and priority conflict). None of these
was re-opened: each needs heavy compute, a long formalization campaign or
large infrastructure, all excluded by the standing policy.

Scope decision for this cycle: extend the modular-identity line already used
in cycles 03 and 05, rather than attack the full conjecture or the remaining
hard residue class n == 1 (mod 24) wholesale. The choice is justified by
standard methods only; it is not a claim that other approaches are impossible.
