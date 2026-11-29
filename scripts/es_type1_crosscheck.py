"""Cycle 06 independent cross-check (research in progress artifact).

For a sample of n covered by the type-1 family, use the cycle-04 divisor
solver (a structurally different algorithm) to confirm that a solution
exists, independently of the explicit formula in es_type1_predicate.py.

All checks are exact integer checks via the retained cycle-04 predicate.
"""

from es_independent_predicate import has_solution_divisor


def family_sample(limit_n=200, count=80):
    out = []
    for b in range(1, 17):
        m = 4 * b - 1
        j = 1
        while True:
            n = j * m - b
            if n > limit_n:
                break
            out.append((b, n))
            j += 1
    return sorted(set(out), key=lambda t: (t[1], t[0]))[:count]


if __name__ == "__main__":
    sample = family_sample()
    sample.append((3, 1009))  # the notable prime outside the standard Mordell list
    fail = []
    for b, n in sample:
        ok, detail = has_solution_divisor(n)
        if not ok:
            fail.append((b, n, detail))
    print("sample size:", len(sample))
    print("independent solver failures:", len(fail))
    if fail:
        print("first failures:", fail[:10])
    n = 1009
    ok, detail = has_solution_divisor(n)
    print("n=1009 independent solver:", ok, detail)
