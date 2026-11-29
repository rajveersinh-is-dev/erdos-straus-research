# Cycle 01 — computational exploration log

Date: 2026-11-28. Artifact: `../../scripts/es_explore.py`. Runtime: Python 3.14.6 on Windows.

## Command

`python scripts/es_explore.py 2000`

## Results

- `verified_range=2..2000`, `failures=0`: every n in [2,2000] has an exact-integer triple (x,y,z) satisfying 4xyz = n(xy+xz+yz), found by the search and rechecked by `valid()`.
- `identity_check_failures=0`: the explicit identities for n ≡ 3 (mod 4), n ≡ 2 (mod 3), and n ≡ 4 (mod 6) all check exactly.
- `oeis_A073101_mismatches=[]`: distinct-solution counts for n=3..19 match the values quoted from OEIS A073101 in the literature (1,1,2,5,5,6,4,9,7,15,4,14,33,22,4,21,9). This is an independent check against published data.
- `derived_family_hits`: only (u,v,w)=(1,3,1), i.e. the already-known n ≡ 2 (mod 3) identity. No new family found in the searched parameter box (u ≤ 6, v,w ≤ 12).
- Solutions were found for all 15 integers in [2,2000] lying in the "uncovered" residues {1,121,169,289,361,529} mod 840; first examples: n=121 → (31,1254,427614), n=169 → (44,1066,304876), n=1009 → (253,85096,1974822872).

## Failed checks and corrections (logged per integrity policy)

1. First run crashed: two-term identity for n ≡ 3 (mod 4) returned a 2-tuple where the checker expected 3. Fixed by splitting one unit fraction into two equal halves. No mathematical claim was affected.
2. Naive conjecture tested: "for every n ≡ 1 (mod 4), the greedy first denominator x=(n+3)/4 admits a 3-term completion." **Refuted** by finite check: 31 exceptions in [5,2000], beginning 49, 73, 169, 193, 241, 313, 361, 409, 433, 553. Recorded as a failed conjecture; no theorem claimed.
3. Novelty attempt failed: the parametric family search produced only the known n ≡ 2 (mod 3) identity. No new identity claimed.
4. Status correction from independent audit: the verification bound in the secondary source was stale (10^17); arXiv:2509.00128 claims 10^18. Also, Terzi's 198 bad classes mod 120120 supersede Mordell's list, and several 2024–2026 preprints claim new identity families. See `../../knowledge/SOURCES.md`.

## Interpretation

Nothing here proves the conjecture. The finite verification to 2000 is far below published bounds and is a reproducibility exercise, not a new record. The value of this run is (a) exact code with published-data cross-check, (b) explicit refutation of a tempting pattern, (c) a baseline for the next cycle.

Next cycle: independent reimplementation of the search by a separate verifier, then extend the verified range as far as reproducible within budget, and check any proposed family against the 2026 preprints before claiming novelty.

Status: `exploratory`.
