# Cycle 04 summary

- Candidate: Erdős–Straus conjecture. Scope: verification method only.
- New: independent divisor-based exact existence predicate, probed on n=2..20000 with zero failures; two algorithms cross-checked on n=2..5000 with zero disagreements. Two known residue families rechecked exactly.
- Status: `verified finite range`. No theorem, no universal proof, no novelty, no publication. The conjecture remains open; literature verification already reaches 10^18, so this bound is for cheap reproducibility only.
- Adversarial review: see ADVERSARIAL.md.
- Files: VERIFICATION.md, VERIFICATION_ENV.txt, exact_probe_output.json, identity_3_mod_4_output.json, identity_2_mod_3_output.json, crosscheck_output.json. Code: scripts/es_independent_predicate.py, scripts/es_residue_family_predicates.py, scripts/es_crosscheck.py.
