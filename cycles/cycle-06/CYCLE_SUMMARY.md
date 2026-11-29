# Cycle 06 summary — general modular type-1 identity for 4/n

Date: 2026-11-29 (UTC). Real stage: `mathematically verified / novelty none`.
Not a new theorem, not peer reviewed, not published. Erdős–Straus remains open.

## Result (manuscript form)

**Claim N.** Let a ≥ 1 and n ≥ 2 be integers with (4a−1) | (n+a). Put

    x = a(n+a)/(4a−1),   y = an,   z = n(n+a)/(4a−1).

Then x, y, z are positive integers and 4/n = 1/x + 1/y + 1/z.

*Proof.* Let d = 4a−1 and j = (n+a)/d ∈ Z_{≥1}. Then x = aj, y = an, z = nj,
all positive integers. Over the common denominator an(n+a),

    1/x + 1/y + 1/z = d/(a(n+a)) + 1/(an) + d/(n(n+a))
                    = (dn + (n+a) + da)/(an(n+a))
                    = ((d+1)(n+a))/(an(n+a)) = (d+1)/(an) = 4a/(an) = 4/n. ∎

No ordering or distinctness is asserted; y = z iff n = 2a(2a−1).

Special cases: a = 1 gives the classical Mordell identity n ≡ 2 (mod 3);
a = 3 gives n ≡ 8 (mod 11), including n = 1009, the smallest prime outside
Wikipedia's displayed Mordell list.

## Verification actually performed

- Exact integer probes (`scripts/es_type1_predicate.py`, Python `int` only):
  20,000 decoded pairs (a = 1..16, j = 1..1250), 0 failures; a = 3 family
  n = 8..21997 step 11, 2,000 values, 0 failures. Full outputs in
  `exact_probe_output.json`, `exact_probe_b3_output.json`.
- Independent divisor-factorisation solver (cycle-04 method): 81 sampled
  covered n, 0 failures; n = 1009 witness (253, 85100, 944524900) confirmed.
- Symbolic re-derivation: SymPy 1.14.0 `simplify(...) = 0`.
- Blind adversarial review: 6 objections — 5 rebutted, 1 accepted as a limit
  of finite evidence only; no correctness objection sustained. See
  `ADVERSARIAL.md`.
- Python 3.14.6; sympy 1.14.0 used only for the symbolic cross-check.

## Novelty and limits

Novelty: **none**. Claim N is the c = 1, d = 1 specialization of the
Blanco–Elsholtz parametrization recorded on Erdős Problems #242 (accessed
2026-11-29); a = 1 is Mordell's classical identity. The n = 1009 instance is an
application, not a priority claim. Web search returned HTTP 402 (quota), so the
literature check used direct page fetches; Mordell (1967) and Blanco–Elsholtz
(2022) full texts were not read. Verification bounds 10^17 (Wikipedia) and
10^18 (Erdős Problems) are source-specific and were not independently checked.

Giuga numbers were not advanced (no small doable sub-result identified). Eight
other candidates remain dropped on feasibility grounds; see `FEASIBILITY.md`
and `cycles/cycle-02/FEASIBILITY_LEDGER.md`. No heavy compute, no long
formalization campaign, no large infrastructure. No journal submission, public
preprint or public repo.
