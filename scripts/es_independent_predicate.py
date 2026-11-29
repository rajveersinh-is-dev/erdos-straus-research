"""Independent exact predicate for the Erdos-Straus equation.

Claim P(n): for integer n >= 2 there exist positive integers x <= y <= z with
    4xyz = n(xy + xz + yz)      (equivalently 4/n = 1/x + 1/y + 1/z).

This is an INDEPENDENT reimplementation. The earlier search (es_explore.py)
loops over y in a bounded interval and tests divisibility. Here the two-term
remainder 1/y + 1/z = a/b is solved by the factorisation identity

    (a*y - b)(a*z - b) = b**2,

enumerating divisors of b**2 built from factorint(b). All arithmetic uses
Python int / sympy exact integers; no floating point in the decision path.

Usage with the exact-verification skill:
    python scripts/exact_probe.py scripts/es_independent_predicate.py \
        has_solution_divisor 2 3000
"""

from math import gcd

from sympy import factorint


def _divisors_of_square(b):
    """All positive divisors of b**2, built exactly from the factorisation of b."""
    divs = [1]
    for p, e in factorint(b).items():
        powers = [p ** k for k in range(2 * e + 1)]
        divs = [d * pw for d in divs for pw in powers]
    return divs


def has_solution_divisor(n):
    """Return (True, witness) if a solution exists, else (False, reason).

    Witness is the string "x=..,y=..,z=.." for the first solution found.
    domain: integer n >= 2. For n < 2 the claim is not made.
    """
    if n < 2:
        return (False, "domain is n >= 2")

    # Necessarily n/4 < x <= 3n/4 for a positive sorted solution.
    for x in range(n // 4 + 1, 3 * n // 4 + 1):
        A = 4 * x - n
        B = n * x
        if A <= 0:
            continue
        g = gcd(A, B)
        a, b = A // g, B // g  # 4/n - 1/x = a/b in lowest terms

        # 1/y + 1/z = a/b  <=>  (a*y-b)(a*z-b) = b^2.
        # With y <= z we have d := a*y-b <= b, and d divides b^2.
        for d in _divisors_of_square(b):
            if d > b:
                continue
            if (d + b) % a:
                continue
            y = (d + b) // a
            if y < x:
                continue
            e = (b * b) // d
            if (e + b) % a:
                continue
            z = (e + b) // a
            if z < y:
                continue
            # Final exact check of the original equation.
            if 4 * x * y * z == n * (x * y + x * z + y * z):
                return (True, f"x={x},y={y},z={z}")
    return (False, "no solution found in complete search")


if __name__ == "__main__":
    for m in range(2, 31):
        ok, detail = has_solution_divisor(m)
        print(m, ok, detail)
