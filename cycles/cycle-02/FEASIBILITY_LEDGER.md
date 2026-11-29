# Cycle 02 — feasibility ledger

Date: 2026-11-28. Policy from user: target doable problems; favor short self-contained proofs, small finite computations and standard methods; skip work needing heavy compute, long formalization campaigns or large infrastructure. Every candidate is recorded with its feasibility decision and the reason for dropping it.

Status: `exploratory`. This ledger is a lab judgment, not a literature result.

| Candidate | Decision | Feasibility reason |
|---|---|---|
| Erdős–Straus conjecture | KEEP (primary) | Statement is an exact Diophantine equation; explicit identities check by polynomial expansion; small finite computation is enough to test a proposed class. No heavy compute or long formalization required. |
| Giuga numbers / Agoh–Giuga | KEEP (secondary) | Finite searches over known numbers and congruences use standard arithmetic; a small self-contained result on the arithmetic-derivative characterization is plausible. |
| Collatz conjecture | DROP | Published verification reaches 2.36×10^21 (heavy compute); progress needs analytic measure arguments or general theorems, not a short self-contained proof. |
| Odd perfect numbers | DROP | Requires deep divisor-function theory and very large computational constraints (N > 10^1500 claimed); no small finite computation yields a theorem here. |
| Twin prime conjecture | DROP | Requires sieve/analytic number theory infrastructure (Zhang–Maynard–Polymath); beyond standard methods for a short proof. |
| Birch and Swinnerton-Dyer | DROP | Requires elliptic-curve L-functions, Iwasawa theory and extensive formalization; no doable small computation proves the conjecture. |
| P versus NP | DROP | Three known proof barriers; no short self-contained method; claimed approaches rely on large formalizations. |
| Hodge conjecture | DROP | Deep algebraic geometry; known cases require Lefschetz theory, not small finite computation. |
| Riemann hypothesis | DROP | The reported 2026 proof uses Langlands-scale mathematics and a large Lean formalization (per fetched source); long formalization campaign, excluded by policy. |
| Navier–Stokes existence and smoothness | DROP | PDE blowup constructions with disputed formalization and priority conflict; heavy infrastructure, excluded by policy. |

## Consequence for cycle 02

Work stays on the two KEEP candidates, Erdős–Straus primary. Next steps are limited to: (1) hand-checking explicit identities by expansion, (2) small finite computations with exact integers, (3) short adversarial searches for counterexamples to narrowly stated lemmas. No heavy compute, no formalization campaign, no infrastructure build.
