# Cycle 03 — manuscript (research in progress)

Working note, not a submission, not a preprint. Status of the whole cycle: verified lemma, novelty none; Erdős–Straus conjecture remains open.

## Result

Let n >= 2 with odd part q = n/2^v2(n). If q ≡ 3 (mod 4), then 4/n is the sum of three distinct unit fractions, with an explicit triple depending polynomially on q and 2^v2(n). The set of such n has natural density 1/2.

## Proof sketch

q = 4t+3, A = (q+1)/4 = t+1. Then 1/A + 1/(qA) = (q+1)/(qA) = 4/q. Split the second term by 1/k = 1/(k+1) + 1/(k(k+1)) with k = qA. Scale by 1/2^a where a = v2(n). Ordering x < y < z follows from qA + 1 > A and qA >= 3. Full proof: `PROOF.md`.

## Verification

Exact finite check of the predicate on n in [2,20000], step 1, zero failures; 9997 covered n; library versions, exact command and full output in `VERIFICATION.md`. Finite evidence only; universality comes from the proof.

## Literature reassessment (2026-11-28)

Erdős Problems #242 (last edited 2026-05-07, accessed 2026-11-28) confirms: it suffices to prove for prime n; verified for all n <= 10^18 [MiDu25]; Obláth's sufficient condition n+1 divisible by a prime ≡ 3 mod 4; Mordell's bad classes mod 840; Terzi's 198 bad classes mod 120120; Vaughan's exception bound; Elsholtz–Tao and Elsholtz–Planitzer solution-count results; Bright–Loughran no Brauer–Manin obstruction. Our bound 20000 is far below 10^18, so no computational novelty. The identity for n ≡ 3 mod 4 is classical, and dyadic scaling is elementary, so this result is not new.

Note: our covered set S is not a subset of Obláth's set — e.g. n = 7 has odd part 7 ≡ 3 mod 4 but n+1 = 8 has no prime factor ≡ 3 mod 4. The two sufficient conditions overlap but neither contains the other.

## Honest status

- Claim P: proved by expansion; exact-checked on [2,20000]; novelty none.
- Claim D (density 1/2): elementary counting; exact count matches at N=20000; novelty none.
- Erdős–Straus conjecture: open. No new case beyond classical identities. No publication, no submission, no preprint.
