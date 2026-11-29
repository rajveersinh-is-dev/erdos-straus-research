# Cycle 06 — general modular type-1 identity for 4/n

Run date: 2026-11-29 (UTC). Status: `mathematically verified / novelty none`.
The identity below has a complete short proof and two exact finite checks.
It is a specialization of a known parametrization; no new mathematics is
claimed. The Erdős–Straus conjecture itself remains open. No publication,
submission, preprint or public release.

## Claim N (proved)

Let a >= 1 and n >= 2 be integers with (4a - 1) | (n + a). Define

    x = a(n + a)/(4a - 1),   y = a*n,   z = n(n + a)/(4a - 1).

Then x, y, z are positive integers and

    4/n = 1/x + 1/y + 1/z     (equivalently 4xyz = n(xy + xz + yz)).

No ordering x <= y <= z is asserted: for a = 2, n = 5 the triple is
(x, y, z) = (2, 10, 5), and permutations of the three denominators are
equally valid. Distinctness is not asserted either: y = z occurs exactly
when n = 2a(2a-1) (e.g. a=1, n=2 gives (1,2,2); a=2, n=12 gives
(4,24,24)). x = y and x = z never occur in the domain. For n >= 3 a
non-distinct solution can be converted to a distinct one by the standard
replacement given on the Wikipedia page, so this does not affect the
conjecture; the claim here is only positivity plus the identity.

### Short proof

Let m = 4a - 1 and s = n + a. By hypothesis m | s, so x = a*s/m and
z = n*s/m are integers; y = a*n is an integer. Since a >= 1 gives m >= 3
and n >= 2 gives s >= 3, all three are positive.

Then, over the common denominator a*n*s:

    1/x + 1/y + 1/z = m/(a*s) + 1/(a*n) + m/(n*s)
                    = (m*n + s + a*m) / (a*n*s)
                    = ((4a-1)*n + (n+a) + a*(4a-1)) / (a*n*s)
                    = (4a*n - n + n + a + 4a*a - a) / (a*n*s)
                    = 4a*(n+a) / (a*n*s)
                    = 4/n.    QED

Special cases:
- a = 1: m = 3, condition n == 2 (mod 3), giving
  (x, y, z) = ((n+1)/3, n, n(n+1)/3), the classical Mordell identity.
- a = 3: m = 11, condition n == 8 (mod 11). This contains n = 1009
  (1009 = 11*91 + 8), the smallest prime that Wikipedia says is not covered
  by its displayed Mordell identities. Formula gives (276, 3027, 92828).

## Domain and exact checks

Predicates in `scripts/es_type1_predicate.py`, Python `int` only, no floating
point in the decision path. Each predicate tests positivity and the integer
identity `4*x*y*z == n*(x*y + x*z + y*z)`; it does not divide by anything
except exact `//` after a divisibility test.

Check 1 — decoded pairs (broad family sweep):

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/es_type1_predicate.py es_type1_identity 0 19999

Predecode: a = 1 + (k mod 16), j = 1 + (k // 16), n = j(4a - 1) - a.
Every k >= 0 satisfies n >= 3a - 1 >= 2 and n + a = j(4a - 1), so the
domain hypothesis holds by construction. k = 0..19999 gives 20000 pairs
with a = 1..16 and j = 1..1250. Full output `exact_probe_output.json`:

    {"end": 19999, "failed": 0, "first_failures": [], "passed": 20000,
     "predicate": "es_type1_identity", "start": 0, "step": 1, "tested": 20000}

Check 2 — the a = 3 family specifically (n == 8 mod 11):

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/es_type1_predicate.py es_type1_b3 8 21997 --step 11

Full output `exact_probe_b3_output.json`:

    {"end": 21997, "failed": 0, "first_failures": [], "passed": 2000,
     "predicate": "es_type1_b3", "start": 8, "step": 11, "tested": 2000}

Domain justification for both bounds: 20000 and 2000 are arbitrary finite
cutoffs chosen for cheap reproducibility, matching the order of earlier
cycles' bounds. They are finite evidence only, never a universal proof.
n < 2 and a < 1 are outside the claim and are not probed as successes.

Environment `VERIFICATION_ENV.txt`: Python 3.14.6; sympy 1.14.0 installed
but not used by the two predicates (it is used only by the independent
cross-check below, for exact integer factorisation).

## Independent verification

`scripts/es_type1_crosscheck.py` uses the retained cycle-04 divisor solver
`has_solution_divisor` from `scripts/es_independent_predicate.py`, which
finds a solution by factoring b^2 in `(a*y-b)(a*z-b) = b^2` and enumerating
divisors — structurally different from the explicit formula above.

- 81 covered n (all family members <= 200 for a = 1..16, plus n = 1009):
  0 failures; each n has at least one valid solution by exact search.
- n = 1009 independently returns witness x=253, y=85100, z=944524900,
  distinct from this cycle's formula witness (276, 3027, 92828); both
  satisfy the equation exactly.

This checks existence independently; it does not re-prove the formula.

## Literature reassessment and novelty

Direct page fetches on 2026-11-29 (web-search integration returned HTTP 402
quota error; noted as a failure, not a silent fallback):

- Wikipedia, "Erdős–Straus conjecture":
  https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Straus_conjecture
  Greedy gives at most three terms for n not 1 or 17 mod 24; 17 mod 24 is
  covered by the n == 2 mod 3 identity, so greedy + that identity leave
  only n == 1 mod 24. Mordell's displayed identities cover moduli 3, 4, 5,
  7, 8; combinations cover all n except residues {1, 121, 169, 289, 361,
  529} mod 840; the smallest prime not covered by those is 1009. Verification
  to 10^17 is claimed there.
- Erdős Problems #242:
  https://www.erdosproblems.com/242
  States (Blanco–Elsholtz 2022, Theorem 1) an equivalence: for every prime p
  there exist integers a, c, d >= 1 with either
  p == -a/c (mod 4acd-1) or p == -(4c^2 d+1)/k (mod 4cd) for some k | 4c^2 d+1.
  Claim N is exactly the c = 1, d = 1 specialization of the first branch
  (congruence n == -a mod (4a-1)) together with the explicit witness triple.
  The page cites verification to 10^18 [MiDu25] and Mordell's 840-modulus
  result. The 10^17 and 10^18 figures are source-specific and were not
  independently verified here.
- arXiv abstract 1001.1100 (Ionascu–Wilson, "On the Erdos-Straus conjecture"):
  https://arxiv.org/abs/1001.1100 — abstract only; confirms an extension of
  Mordell's theorem exists. Full text not read.

Novelty classification: **none.** Claim N is a specialization of the known
Blanco–Elsholtz parametrization recorded on the Erdős Problems page; a = 1
is Mordell's classical n == 2 mod 3 identity. The n = 1009 instance is an
application of the a = 3 branch, not a new theorem and not a priority claim.
No statement about novelty beyond these accessed sources is made.

## Honest limits

- Two finite exact checks (20000 + 2000) support the claim; the short proof,
  not the checks, establishes it for every a >= 1 and n in the domain.
- The Erdos-Straus conjecture for all n >= 2 is untouched and open.
- No formalisation, peer review, submission, preprint or public release.
- Giuga was not advanced: no small doable sub-result identified this cycle.
- Mordell (1967) and Blanco–Elsholtz (2022) full texts were not read; the
  parametrization attribution rests on the Erdős Problems #242 entry.
