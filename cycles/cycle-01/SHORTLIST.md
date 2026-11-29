# Cycle 01 — Candidate shortlist and ranking

Date: 2026-11-28. Sources: `../../knowledge/SOURCES.md`.

## Scoring definition

Scores are 1 (worst) to 10 (best), assigned by this lab, not measured facts.

- **Novelty**: room for a genuinely new, modest, checkable contribution, given how worked-over the problem is. A problem with a widely claimed solution scores low because the contribution space is contested, not because the claim is accepted.
- **Significance**: importance of the problem or of a partial result to mathematics.
- **Feasibility**: chance this lab can produce a correct partial result in near-term cycles.
- **Verifiability**: ease of independent checking by proof, computation, and (where applicable) formalization.

Mean is unweighted. Tie-break: significance, then verifiability.

| Rank | Problem | Nov | Sig | Feas | Ver | Mean | Literature status (as fetched) |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | **Erdős–Straus conjecture** | 4 | 6 | 4 | 5 | **4.75** | Open; verification to 10^18 claimed (arXiv:2509.00128); density-zero counterexample set; identities crowded but reproducible-computation path open; Mordell obstruction |
| 2 | Giuga numbers / Agoh–Giuga conjecture | 5 | 5 | 4 | 5 | 4.75 | Open; 13 known numbers; odd Giuga and Giuga∩Carmichael open |
| 3 | Collatz conjecture | 3 | 8 | 3 | 4 | 4.50 | Open; verified to 2.36×10^21; strong almost-all results; k-cycle bounds |
| 4 | Odd perfect number existence | 4 | 7 | 3 | 4 | 4.50 | Open; N > 10^1500, ≥10 distinct prime factors |
| 5 | Twin prime conjecture | 2 | 9 | 2 | 3 | 4.00 | Open; bounded gaps ≤ 246 |
| 6 | Birch and Swinnerton-Dyer conjecture | 2 | 9 | 2 | 3 | 4.00 | Open; rank 0/1 cases proven |
| 7 | P versus NP problem | 1 | 10 | 1 | 2 | 3.50 | Open; three known proof-technique barriers; many refuted claims |
| 8 | Hodge conjecture | 2 | 9 | 1 | 2 | 3.50 | Open; low-dimensional cases known |
| 9 | Riemann hypothesis | 1 | 10 | 1 | 2 | 3.50 | **Claimed solved Nov 2026** per source; Lean formalization endorsed per source; not fully understood. Unverified by this lab. |
| 10 | Navier–Stokes existence and smoothness | 1 | 10 | 1 | 2 | 3.50 | **Claimed blowup results 2026** with formalization-fidelity dispute and priority dispute. Unverified by this lab. |

## Selection: Erdős–Straus conjecture (rank 1)

Reasons:

1. **Statement is finite and exact**: for every n ≥ 2, positive integers x,y,z satisfy 4xyz = n(xy+xz+yz). A claimed counterexample is a finite, independently checkable certificate; a claimed identity is checkable by polynomial expansion.
2. **Three verification channels are all available**: independent arithmetic proof, exact-integer computation, and straightforward formalization of any explicit identity.
3. **Room for a modest correct theorem**: the identity route is crowded (2024–2026 preprints claim many families), so a bare new identity is weakly novel. The stronger path is a rigorous, reproducible computational artifact: open exact code, exact solution counts, explicit residue-class certificates, and independent reimplementation. The Mordell obstruction rules out a complete covering system, so naive coverage claims must be rejected.
4. **Tie-break over Giuga**: equal mean; Erdős–Straus has higher significance and a longer, more structured literature base for a referee-style check.

## What was deliberately not selected

- Riemann / Navier–Stokes: not because the claims are accepted, but because the contribution space is in flux and contested; an autonomous lab cannot establish priority or novelty there quickly.
- Mega-problems (P/NP, Hodge, BSD, twin primes): low feasibility; a false grand claim is worse than a small correct one.

## Audit corrections applied (2026-11-28)

An independent audit of arXiv abstracts corrected three Wikipedia-derived claims: verification reaches 10^18 (claimed), Terzi's 198 bad classes mod 120120 supersede Mordell's residue list, and multiple 2024–2026 preprints claim new identity families. The ranking is unchanged, but the selected contribution path is now the reproducible computational artifact rather than a first-identity claim. See `../../knowledge/SOURCES.md`.

Status of this shortlist: `exploratory`. Novelty scores are lab judgments, not verified literature findings; arXiv claims are authors' abstracts, not checked proofs.
