"""Reproduce cycle-04 exact probes and save their full stdout as UTF-8.

Usage: python scripts/run_cycle04_probes.py
Writes the four output files in cycles/cycle-04/ without a BOM.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBE = ROOT / ".agents/skills/exact-verification/scripts/exact_probe.py"
OUT = ROOT / "cycles/cycle-04"

JOBS = [
    ("VERIFICATION_ENV.txt", None),
    ("exact_probe_output.json", [sys.executable, str(PROBE),
     "scripts/es_independent_predicate.py", "has_solution_divisor", "2", "20000"]),
    ("identity_3_mod_4_output.json", [sys.executable, str(PROBE),
     "scripts/es_residue_family_predicates.py", "identity_3_mod_4", "3", "19999", "--step", "4"]),
    ("identity_2_mod_3_output.json", [sys.executable, str(PROBE),
     "scripts/es_residue_family_predicates.py", "identity_2_mod_3", "2", "20000", "--step", "3"]),
    ("crosscheck_output.json", [sys.executable, "scripts/es_crosscheck.py", "5000"]),
]

ENV_TEXT = ("python=" + sys.version.split()[0] + "\nsympy=1.14.0\n")

for name, cmd in JOBS:
    if cmd is None:
        text = ENV_TEXT
    else:
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                              encoding="utf-8")
        if proc.returncode not in (0, 1):
            raise SystemExit(f"probe failed for {name}: {proc.stderr}")
        text = proc.stdout
    (OUT / name).write_text(text, encoding="utf-8", newline="\n")
    print(name, "->", text.strip())
