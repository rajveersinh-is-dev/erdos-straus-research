# Research Log

Persistent, append-only. Newest entry at top. Status vocabulary and prohibitions: see INTEGRITY_POLICY.md.

## 2026-11-29 — Cycle 10 (no new verified content; no repo)

- Three candidate extensions were examined and dropped on feasibility grounds; none was attempted as a claim and no repo was created.
- Erdos-Straus: extending the independent divisor-based exact check from n <= 20000 to n <= 100000 was rejected as heavy compute. The solver loops over roughly n/2 values of x per n and factors b exactly, so the cost scales about 25x the cycle-04 run. The single consolidated repo already holds the 20000 verification; no new result is claimed.
- Giuga: classifying five-prime Giuga numbers was rejected because the integrality equation for k=5 leads to a three-variable Diophantine equation requiring non-short case analysis; it does not fit the standing short-proof policy. The only known five-prime entry, 66198, remains a fact from the literature, not a lab result.
- Erdos-Straus identities: no further small non-classical family identified after cycles 03, 05 and 06; skipped, not refuted.
- No failed check, no fabricated result. `INDEX.md` records the skip; no new private repo was created.

## 2026-11-29 — Cycle 09 (at-most-four-prime Giuga classification proved, novelty none)

- Candidate advanced: Giuga (secondary). Erdős–Straus not advanced; no heavy compute or formalisation.
- Claim G4 proved: the only Giuga numbers with at most four distinct prime factors are 30, 858 and 1722. Lemma I: for squarefree n with prime divisors p_i, sum 1/p_i - 1/n is an integer iff the Giuga congruences hold; referee strengthened this by showing integrality itself forces squarefreeness. Lemma II: for k <= 4 the integer is exactly 1. k=3 forces p=2,q=3,r=5; k=4 forces p=2,q=3 and (r-6)(s-6)=35, giving (r,s)=(7,41) and (11,13). Full proof in `cycles/cycle-09/VERIFICATION.md`.
- Exact checks via `scripts/giuga_four_prime_predicate.py` (Python int and Fraction, Python 3.14.6): classification implication on n=2..200000 (199,999 points, 0 failures); integrality equivalence on squarefree 2..4-prime n in 2..20000 (19,999 points, 0 failures). Outputs in `cycles/cycle-09/`.
- Literature: Wikipedia "Giuga number" (fetched 2026-11-29) says its list is complete for numbers with 8 or fewer prime factors; its only entries with at most four primes are 30, 858, 1722. Referee also cited OEIS A007850 comments (Sondow 2014 characterization) and Borwein et al. 1996; primary papers not read. Novelty: none.
- Blind adversarial review: six objections — four rebutted, one accepted as a limit of finite evidence, one sustained on novelty but rebutted on truth; zero sustained correctness objections. Referee independently brute-forced 4 <= n <= 300000 (30, 858, 1722, 66198; only first three in domain). Recorded in `cycles/cycle-09/ADVERSARIAL.md`.
- New private repo created: https://github.com/rajveersinh-is-dev/giuga-four-prime-20261129T0739Z. Conjecture status unchanged: open. No publication, submission or public release.

## 2026-11-29 — Cycle 08 (three-prime Giuga uniqueness proved, novelty none)

- Candidate advanced: Giuga (secondary). Erdős–Straus not advanced (no further small non-classical case); no heavy compute or formalisation.
- Claim G3 proved: if n = p*q*r with distinct primes p < q < r is Giuga, then (p,q,r) = (2,3,5), n = 30. Steps: pq-1 = k r with 1 <= k < p; q | p+k forces k = q-p; (q-p)(qr-1) = p q^2 - 2q + p forces p | 2q, so p = 2; then k <= p-1 gives q = 3, r = 5. The blind referee supplied the sharper final step (lab's original allowed q=5, same n). Full proof in `cycles/cycle-08/VERIFICATION.md`.
- Exact checks via `scripts/giuga_three_prime_predicate.py` (Python int only, Python 3.14.6): implication on n=2..200000 (199,999 points, 0 failures) and derived pair constraint on 10,000 decoded pairs, 0 failures. First run failed with `ModuleNotFoundError` (probe loads predicates by file path); fixed by inserting the predicate directory into `sys.path`, rerun passed; failure recorded. SymPy 1.14.0 gave 0 for the step-3 algebra. Outputs in `cycles/cycle-08/`.
- Literature: direct fetches of Wikipedia "Giuga number" and MathWorld "Giuga Number". Wikipedia says the known list is complete for numbers with 8 or fewer prime factors and its only three-factor entry is 30 = 2*3*5; referee drew the same conclusion and downgraded the initial `novelty unresolved` classification to **none**. Primary papers (Borwein et al. 1996; Butske et al. 2000) not read; no specific theorem citation claimed.
- Blind adversarial review: six objections — three rebutted, one sustained against the finite evidence only, two accepted as limits; zero sustained against correctness. Referee independently brute-forced squarefree pqr <= 2,000,000 and swept p,q <= 20000; only (2,3,5) in both. Recorded in `cycles/cycle-08/ADVERSARIAL.md`.
- New private repo created: https://github.com/rajveersinh-is-dev/giuga-three-prime-20261129T0734Z. Conjecture status unchanged: open. No publication, submission or public release.

## 2026-11-29 — Standing schedule change: continuous cycles

- User correction: run research cycles continuously instead of hourly. OpenBot's shortest allowed routine interval is 3 minutes, so the active `Research cycle` routine now fires every 3 minutes (anchor 2026-11-29T07:31:11Z; next run 07:34:11Z, 13:04 IST). An intervening request for 20 minutes was superseded before being applied.
- The routine's instruction, policies and the single-Erdos-Straus-repo rule are unchanged. The paused Weekly lab heartbeat stays paused.

## 2026-11-29 — Standing rule change: one Erdős–Straus repo only

- User correction: for everything in Erdős–Straus, make one repo only and store everything there. This overrides the per-cycle repo rule for that candidate only. Other candidates keep one private repo per verified cycle, named kebab-case problem slug + UTC timestamp.
- Canonical repo: https://github.com/rajveersinh-is-dev/erdos-straus-research. All Erdős–Straus findings from cycles 01-06 are copied into it; no further Erdős–Straus repo will be created. The five earlier cycle repos (cycle-02..06) were deleted on 2026-11-29 after the user approved an explicit confirm card: `erdos-straus-20261128T1649Z`, `erdos-straus-odd-part-identity-20261128T1803Z`, `erdos-straus-independent-check-20261129T0311Z`, `erdos-straus-v2-one-identity-20261129T0403Z`, `erdos-straus-modular-family-20261129T0520Z`. Only the consolidated repo remains. Their content was copied byte-for-byte into it before deletion. A pre-existing public repo `erdos-straus-conjecture-investigation` (created 2026-10-12, not created by this lab) was left untouched. `INDEX.md` updated to a single consolidated row.
- The hourly Research cycle routine's instruction must be updated to this rule; the paused Weekly lab heartbeat stays paused.

## 2026-11-29 — Cycle 07 (two classical Giuga lemmas proved, novelty none)

- Candidate advanced: Giuga numbers (secondary), not previously advanced. Erdős–Straus not advanced: no further small non-classical case identified; recorded as a skip, not a failure. No heavy compute, formalisation or large infrastructure.
- Claim G1 proved: a Giuga number is squarefree. If p² | n with m = n/p, then p | m so m − 1 ≡ −1 mod p, contradicting p | (m − 1). Claim G2 proved: no semiprime n = pq is Giuga; p = q is excluded by G1, and for p < q the q-condition q | (p − 1) is impossible since 0 ≤ p − 1 < q. Both are textbook properties; full proofs in `cycles/cycle-07/VERIFICATION.md`.
- Exact checks via `scripts/giuga_predicates.py` (Python `int` only, exact trial division, Python 3.14.6): both universal implications probed on n = 2..20000 (19,999 points each, 0 failures), non-vacuous at 30, 858 and 1722, the only Giuga numbers in range; first five listed Giuga numbers with printed factorisations, 5/5 passed. Finite evidence only; the proofs establish the lemmas. Outputs in `cycles/cycle-07/exact_probe_*.json`.
- Literature: direct fetch of Wikipedia "Giuga number" (2026-11-29). Both properties are stated there as known, along with the first five values and factorisations. Web search not used; no research paper read. Novelty: none.
- Blind adversarial review: fresh subagent with claims/definition/domain/output only, no proof reasoning. Nine objections — six rebutted, three accepted as limits (finite probes cannot prove a universal claim; predicate code not auditable by the referee; known-result status affects priority, not truth), zero sustained correctness objections. Recorded in `cycles/cycle-07/ADVERSARIAL.md`.
- New private repo created: https://github.com/rajveersinh-is-dev/giuga-squarefree-20261129T0714Z. Findings and INDEX.md snapshot committed there. Giuga conjecture, infinitude, odd-Giuga and Giuga ∩ Carmichael remain open. No publication, submission or public release.

## 2026-11-29 — Cycle 06 (general modular family proved, novelty none; blind review closed)

- Primary candidate retained: Erdős–Straus. Scope: one parametrized family, short proof, two small exact probes, independent solver cross-check, blind adversarial review, manuscript note. Giuga not advanced (no small doable sub-result); no heavy compute, formalisation or large infrastructure.
- Claim N proved: for a >= 1, n >= 2 with (4a−1) | (n+a), x = a(n+a)/(4a−1), y = an, z = n(n+a)/(4a−1) are positive integers with 4/n = 1/x+1/y+1/z. With d = 4a−1 and j = (n+a)/d, the triple is (aj, an, nj) and the sum telescopes to (d+1)/(an) = 4/n. No ordering or distinctness asserted; y=z iff n = 2a(2a−1). Full proof in `cycles/cycle-06/VERIFICATION.md`.
- Exact probes via `scripts/es_type1_predicate.py`: 20,000 decoded pairs (a=1..16, j=1..1250) and the a=3 family n=8..21997 step 11 (2,000 values), 0 failures in both; Python 3.14.6, sympy 1.14.0 installed but used only for independent symbolic re-derivation (`simplify(...)=0`). Outputs in `cycles/cycle-06/exact_probe_output.json` and `exact_probe_b3_output.json`. Bounds are arbitrary finite cutoffs for reproducibility, not a universal proof.
- Independent check with the cycle-04 divisor solver: 81 sampled covered n, 0 failures; n=1009 witness (253, 85100, 944524900) confirmed distinct from the family witness (276, 3027, 92828).
- Literature (direct fetches; web search HTTP 402 quota): Claim N is the c=1,d=1 specialization of the Blanco–Elsholtz parametrization on Erdős Problems #242; a=1 is Mordell's n ≡ 2 mod 3 identity. Novelty: none. The 10^17 (Wikipedia) and 10^18 (Erdős Problems) verification bounds are source-specific and not independently checked; full texts of Mordell (1967) and Blanco–Elsholtz (2022) were not read.
- Blind adversarial review: fresh subagent with only claim/domain/output, no proof reasoning. Six objections — five rebutted (integrality/positivity, identity, collisions, quantifier/domain defects, known-result suspicion as a correctness threat), one accepted as a limit (finite probes alone do not prove universality; the algebra does). Zero sustained correctness objections. An earlier cycle-06 referee launch had no return in the continuity record; no objections were attributed to it, and a fresh reviewer was used. Recorded in `cycles/cycle-06/ADVERSARIAL.md`.
- New private repo created: https://github.com/rajveersinh-is-dev/erdos-straus-modular-family-20261129T0520Z. Findings, code, adversarial record, manuscript note, continuity log and INDEX.md snapshot committed. Conjecture status unchanged: open. No publication, submission or public release.

## 2026-11-29 — Cycle 05 (proved lemma, novelty none; cycle-04 review closed)

- Primary candidate retained: Erdős–Straus. Scope: one small doable family, exact check, short proof, one blind adversarial reviewer; also resolved cycle 04's still-pending blind review. Giuga not advanced (no small doable sub-result); no heavy compute or formalisation.
- Claim L proved: for n = 2m with m odd, x=(m+1)/2, t=m(m+1)/2, y=t+1, z=t(t+1) gives 4/n = 1/x+1/y+1/z with x<=y<=z. This fills the subcase left by cycle-03 Claim E (v2(n)=1, odd part == 1 mod 4). Proof is two textbook identities (Rhind 2/m split + Fibonacci unit-fraction split); exact telescoping. Full proof in `cycles/cycle-05/VERIFICATION.md`.
- Exact check: `scripts/es_v2_one_predicate.py` via the exact-verification probe on odd m=1..9999, step 2: tested 5000, passed 5000, failed 0; Python 3.14.6, sympy 1.14.0 installed but unused. Output `cycles/cycle-05/exact_probe_output.json`.
- Literature (Wikipedia, accessed 2026-11-29): greedy gives three-term expansions for all n not 1 mod 4, so n==2 mod4 is classical. Novelty: none. Same page says verification to 10^17; cycle-03 attributed 10^18 to Erdős Problems #242. Both recorded as source-specific; not independently checked. Our bound is for cheap reproducibility.
- Blind adversarial review of Claim L: six objections, five rebutted, one sustained (novelty — correctly). Claim correct, not novel. Recorded in `cycles/cycle-05/ADVERSARIAL.md`.
- Cycle 04's pending blind review closed: seven objections — four rebutted, one sustained on blind information then rebutted with the retained exact-check code and 0-invalid-witness cross-check, two accepted (finite check uninformative for the general conjecture; arbitrary cutoff). One displayed witness in the referee's objection was arithmetically wrong and is corrected in the record. See `cycles/cycle-04/ADVERSARIAL.md`.
- New private repo created: https://github.com/rajveersinh-is-dev/erdos-straus-v2-one-identity-20261129T0403Z. Findings and INDEX.md snapshot committed there. Conjecture status unchanged: open. No publication, submission or preprint.

## 2026-11-29 — Cycle 04 (independent verifier, finite evidence only)

- Scope: verification method only, not new mathematics. No new candidate chosen; Erdős–Straus retained. Giuga not advanced this cycle (no small doable sub-result identified); no heavy compute or formalisation attempted.
- New independent algorithm `scripts/es_independent_predicate.py` solves the two-term remainder via `(a*y-b)(a*z-b)=b^2` and exact divisors of b^2, different from the cycle-01 y-loop. Exact probe on n=2..20000: tested 19999, passed 19999, failed 0. Full output and environment in `cycles/cycle-04/VERIFICATION.md`.
- Two classical residue families checked exactly (n≡3 mod4: 5000 samples; n≡2 mod3: 6667 samples), zero failures; correctness only, no novelty.
- Cross-check `scripts/es_crosscheck.py` on n=2..5000: 0 disagreements, 0 invalid witnesses between the two algorithms.
- Adversarial subagent launched with claim/domain/output only, no access to the verification reasoning. Outcome to be recorded in `cycles/cycle-04/ADVERSARIAL.md`.
- New private repo created: https://github.com/rajveersinh-is-dev/erdos-straus-independent-check-20261129T0311Z. Findings and INDEX.md snapshot committed there. Conjecture status unchanged: open. No publication, submission or preprint.
- Integrity note: this run initially overwrote the local cycle-03 `VERIFICATION.md` and `scripts/es_identity_predicates.py` before the earlier cycle was noticed. Both were restored byte-for-byte from the committed cycle-03 repo; the new artifacts were moved to cycle 04. No committed history was altered.

## 2026-11-28 — Cycle 03 (verified lemma, novelty none)

- Primary candidate retained: Erdős–Straus. Scope kept small: one explicit identity, exact integer checks, short proof, one adversarial reviewer.
- Claim P proved and exact-checked: for n whose odd part is 3 mod 4, an explicit triple (x,y,z) satisfies 4/n = 1/x+1/y+1/z with x<y<z. Finite check on [2,20000], step 1, zero failures; 9997 covered n; full output and versions in `cycles/cycle-03/VERIFICATION.md`. Density of covered set = 1/2, exact count matches.
- Literature reassessment: Erdős Problems #242 (accessed 2026-11-28) confirms prime reduction, verification to 10^18, Obláth/Mordell/Terzi partial results. Our bound 20000 is far below the literature bound; the identity is classical. Novelty: none.
- Adversarial subagent (fresh context, claim/domain/output only) returned six objections: two sustained (necessity overstatement, novelty), four rebutted. Recorded with outcomes in `cycles/cycle-03/ADVERSARIAL.md`.
- Claim E added from the sustained necessity objection: the explicit triple is integral iff odd part ≡ 3 mod 4 or v2(n) >= 2; proved by parity and exact-checked on [2,50000], zero failures. Novelty none.
- New private repo created: https://github.com/rajveersinh-is-dev/erdos-straus-odd-part-identity-20261128T1803Z. Findings and INDEX.md snapshot committed there. Conjecture status unchanged: open. No publication, submission or preprint.

## 2026-11-28 — Standing setup update (informational)

- `INDEX.md` is now the canonical cycle map in this folder. Update it every cycle and commit a snapshot of it into that cycle's repo.
- A cycle with no new verified content gets no new repo; record that decision in `INDEX.md` instead. Prune only empty repos I created myself (README only, no committed findings), and log the repo name and reason in `INDEX.md`.
- The `exact-verification` skill is installed and enabled. Before promoting any claim: run `exact_probe.py` with exact integers, save the full output including library version and domain justification, and launch a separate adversarial subagent per kept candidate that does not see the primary proof reasoning. Record all objections and outcomes. (Matches the profile's pre-promotion verification rule.)
- A weekly Monday 09:00 heartbeat routine exists but is paused; do not start it.
- The old `math-research-lab` repo was deleted after a local backup; treat it as history only. Preserved as the cycle-01 row of `INDEX.md` and in the research log.
- Unchanged: hourly research cycle, one private repo per cycle that has new verified content, problem-named repos (kebab-case slug + UTC timestamp), and the feasibility filter.

## 2026-11-28 — Naming correction

- Standing naming rule: each cycle repo is lowercase kebab-case problem slug + UTC timestamp, e.g. `erdos-straus-20261128T1649Z`; append -2 if taken; use `exploration` when no candidate is chosen. One repo per cycle and the feasibility rules are unchanged.
- The cycle-02 repo was renamed from `math-cycle-20261128T1649Z` to `erdos-straus-20261128T1649Z` and verified reachable through the GitHub API. Canonical URL: https://github.com/rajveersinh-is-dev/erdos-straus-20261128T1649Z
- The earlier URL resolves to the same repository; use the canonical slug from here on.

## 2026-11-28 — Cycle 02 (started, new repo policy)

- User correction: each cycle gets its own new private repo named `math-cycle-YYYYMMDDTHHmmZ` (UTC), suffixes -2/-3 if taken. The earlier repo `math-research-lab` holds the cycle-01 commit and is left unchanged.
- New repo created: https://github.com/rajveersinh-is-dev/math-cycle-20261128T1649Z (private, autoInit).
- Feasibility filter applied to all ten candidates; eight dropped with explicit feasibility reasons, Erdős–Straus retained primary and Giuga secondary. See `cycles/cycle-02/FEASIBILITY_LEDGER.md`.
- Cycle-01 finite-check results carried forward as `cycles/cycle-02/BASELINE.md`, labelled prior work.
- Status: exploratory. No theorem, no publication, no external release.

## 2026-11-28 — Cycle 01 (first work completed)

- Ten candidates grounded by direct page fetches; ranked shortlist and selection written to `cycles/cycle-01/SHORTLIST.md`. Selected: Erdős–Straus conjecture.
- Independent novelty audit found stale status in Wikipedia: verification to 10^18 claimed, 198 bad classes mod 120120, and many 2024–2026 identity preprints. Corrections recorded in `knowledge/SOURCES.md` and the shortlist.
- Computational exploration run: exact verification for n=2..2000, zero failures; solution counts for n=3..19 match OEIS A073101. Log: `cycles/cycle-01/EXPLORATION_LOG.md`. Code: `scripts/es_explore.py`.
- Failed checks logged: initial 2-tuple checker crash (fixed); greedy x=(n+3)/4 conjecture refuted (31 exceptions ≤2000); parameter search found only the known n≡2 mod3 identity. No theorem claimed.
- Proof attempt record: `proofs/es-identity-v001.md` (`proof incomplete`).
- Status: exploratory. No publication, submission, or external release actions taken.

## 2026-11-28 — Cycle 01 (started)

- Workspace and integrity policy created.
- Web search provider returned HTTP 402 (quota); switched to direct page fetches via webfetch/browser. Failure logged.
- Candidate shortlist, ranking, and selection: see `cycles/cycle-01/SHORTLIST.md`.
- Proof attempts: see `proofs/`.
- Status: exploratory. No publication actions taken.
