"""Exact-integer predicates for cycle-03 Erdos-Straus verification.

All decision arithmetic uses only int and fractions.Fraction. No floats.

Claim P (finite instance): for every n in [2, N] whose odd part is congruent
to 3 modulo 4, the explicit triple below satisfies 4/n = 1/x + 1/y + 1/z
with positive integers x, y, z.
"""

from fractions import Fraction


def odd_part(n):
    """Largest odd divisor of n (n >= 1)."""
    q = n
    while q % 2 == 0:
        q //= 2
    return q


def v2(n):
    """Exponent of 2 in n (n >= 1)."""
    a = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    return a


def is_covered(n):
    """True iff the odd part of n is 3 mod 4."""
    return odd_part(n) % 4 == 3


def covered_triple(n):
    """Explicit triple for covered n, else None.

    q = odd part of n = 4t + 3, A = (q+1)/4, a = v2(n), s = 2^a.
      x = s*A
      y = s*(q*A + 1)
      z = s*q*A*(q*A + 1)
    """
    q = odd_part(n)
    if q % 4 != 3:
        return None
    a = v2(n)
    s = 1 << a
    A = (q + 1) // 4
    x = s * A
    y = s * (q * A + 1)
    z = s * q * A * (q * A + 1)
    return x, y, z


def es_identity_check(n):
    """Predicate consumed by exact_probe.py.

    On covered n, checks exact equality of Fraction sums. On uncovered n it
    returns True with a 'vacuous' detail; the meaningful domain is recorded
    in the verification record, not encoded in this predicate.
    """
    triple = covered_triple(n)
    if triple is None:
        return (True, "vacuous: odd part not 3 mod 4")
    x, y, z = triple
    lhs = Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
    ok = lhs == Fraction(4, n)
    return (ok, "n=%d triple=(%d,%d,%d) lhs=%s" % (n, x, y, z, lhs))
