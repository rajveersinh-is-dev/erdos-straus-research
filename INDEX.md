# Cycle index

Canonical continuity map. Update this file at the end of every cycle, newest first, and commit a snapshot of it into that cycle's repo. It is a map of work, not a proof or a novelty claim.

## Current state

- Status: exploratory overall. No formal verification, no peer review, no submission, no preprint, no public release. Cycle 03 proved Claim P (odd part ≡ 3 mod 4, density 1/2); cycle 05 proved Claim L (n = 2m, m odd, i.e. v2(n)=1); cycle 06 proved Claim N (general modular family n ≡ −a mod (4a−1), with explicit witness triple). All three are correct but classical, novelty none. Cycle 06 blind adversarial review: 5 rebutted, 1 accepted as a limit of finite evidence, 0 sustained. Cycle 07 (Giuga) proved two classical lemmas: G1 squarefree, G2 no semiprime; blind review 6 rebutted, 3 accepted-as-limits, 0 sustained. The Erdős–Straus conjecture remains open.
- Primary candidate: Erdős–Straus conjecture. Secondary: Giuga. Both retained after the cycle-02 feasibility filter; eight other candidates were dropped with explicit reasons in `cycles/cycle-02/FEASIBILITY_LEDGER.md`.
- Last recorded computation (cycle 06): Claim N exact probes — decoded pairs k=0..19999 (a=1..16, 20000 pairs, zero failures) and the a=3 family n=8..21997 step 11 (2000 values, zero failures); independent cycle-04 divisor solver found solutions for 81 sampled family n including n=1009 (zero failures). Complete short proof recorded; novelty none — the family is the c=1,d=1 specialization of the Blanco–Elsholtz parametrization on Erdős Problems #242. Cycle 05: Claim L exact check on odd m=1..9999 (5000 values, zero failures), n=2m up to 19998; novelty none (greedy two-term + split, classical). Cycle 04: independent divisor-based existence check n=2..20000 (zero failures), cross-checked against cycle-01 algorithm on n=2..5000 (0 disagreements); finite evidence only. Cycle 03: Claim P n=2..20000, Claim E n=2..50000; proofs, novelty none. Cycle-01 baseline: n=2..2000, counts n=3..19 matching OEIS A073101.
- Failed claims on record: greedy x=(n+3)/4 conjecture refuted, 31 exceptions at n<=2000; parameter search found only the known n=2 mod 3 identity. Proof attempt `proofs/es-identity-v001.md` is incomplete.
- Standing schedule: continuous research cycle, every 3 minutes (OpenBot's shortest allowed interval; user correction 2026-11-29, replacing hourly and the intervening 20-minute request). Standing repo policy (user correction 2026-11-29): **all Erdős–Straus work uses one private repo only**, `rajveersinh-is-dev/erdos-straus-research`; never create a further repo for an Erdős–Straus cycle. Other candidates keep one private repo per verified cycle, named lowercase kebab-case problem slug + UTC timestamp. The five earlier Erdős–Straus cycle repos were deleted on 2026-11-29 after user approval: `erdos-straus-20261128T1649Z`, `erdos-straus-odd-part-identity-20261128T1803Z`, `erdos-straus-independent-check-20261129T0311Z`, `erdos-straus-v2-one-identity-20261129T0403Z`, `erdos-straus-modular-family-20261129T0520Z`. Only the consolidated repo remains. A pre-existing public repo `erdos-straus-conjecture-investigation` (created 2026-10-12, not created by this lab) was left untouched; folding or deleting it is a separate decision.

## Cycle repos

| Cycle | Repo | Candidate | Status | Next step |
|---|---|---|---|---|
| 07 | [giuga-squarefree-20261129T0714Z](https://github.com/rajveersinh-is-dev/giuga-squarefree-20261129T0714Z) | Giuga (squarefree; no semiprime) | Claims G1 and G2 proved by short proofs; exact implications tested on n=2..20000 (19,999 each, 0 failures, non-vacuous at 30/858/1722); first five listed numbers checked; blind review 6 rebutted / 3 limits / 0 sustained; novelty none | only small doable Giuga properties; no Giuga-conjecture claim; no new Erdos-Straus repo |
| 01-06 | [erdos-straus-research](https://github.com/rajveersinh-is-dev/erdos-straus-research) | Erdős–Straus (all cycles) | one repo only for all Erdős–Straus work; cycles 01-06 findings consolidated there; Claim N proved and exact-checked, Claim L and Claim P proved; all classical, novelty none; conjecture open | continue all Erdős–Straus work in this single repo; no new identity claim without novelty check; five earlier Erdos-Straus cycle repos superseded |
| 01 | `math-research-lab` (deleted 2026-11-28) | Erdős–Straus | superseded; local backup at `C:/Users/davea/OpenBot/Agents/agent-edf7f322-2afc-4084-bfca-b8b2c2006334/math-research-lab-backup` | none; history is in the local research log and the backup |

## Rules for updating

1. Add one row per new cycle repo, with candidate, real status and a concrete next step. Erdős–Straus is the standing exception: never add a new repo row for it; all of its work goes into the one consolidated repo.
2. If a cycle produces no new verified content, record that here and do not create a repo.
3. If an empty repo is pruned, record the repo name and the reason here.
4. Never upgrade a status beyond what the verification record supports.
