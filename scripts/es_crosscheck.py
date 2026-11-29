"""Cross-check the two independent Erdos-Straus existence algorithms.

Compares the divisor-factorisation predicate (es_independent_predicate) with
the original y-loop search (es_explore) on n=2..N. Both must agree and every
witness must satisfy the exact equation. Finite check only, not a proof.
"""

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def valid(n, t):
    x, y, z = t
    return 4 * x * y * z == n * (x * y + x * z + y * z)


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    ind = load("es_independent_predicate")
    old = load("es_explore")
    mismatches = []
    bad_witness = []
    for n in range(2, N + 1):
        ok_new, _ = ind.has_solution_divisor(n)
        t_old = old.find_solution(n)
        ok_old = t_old is not None
        if ok_new != ok_old:
            mismatches.append(n)
        if ok_old and not valid(n, t_old):
            bad_witness.append((n, t_old))
    print(json.dumps({
        "crosscheck_range": f"2..{N}",
        "disagreements": mismatches[:20],
        "disagreement_count": len(mismatches),
        "invalid_old_witnesses": bad_witness[:20],
        "invalid_witness_count": len(bad_witness),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
