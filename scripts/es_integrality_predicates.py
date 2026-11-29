"""Exact-integer predicates for cycle-03 Claim E (adversarial follow-up).

Decision path uses int and fractions.Fraction only. No floats.
"""

from fractions import Fraction


def odd_part(n):
    q = n
    while q % 2 == 0:
        q //= 2
    return q


def v2(n):
    a = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    return a


def triple_is_integral(n):
    """True iff the explicit triple x,y,z from Claim P is all integers."""
    q = odd_part(n)
    a = v2(n)
    s = 1 << a
    A = Fraction(q + 1, 4)
    x = s * A
    y = s * (q * A + 1)
    z = s * q * A * (q * A + 1)
    return x.denominator == 1 and y.denominator == 1 and z.denominator == 1


def integrality_characterization(n):
    """Claim E: triple integral iff odd part = 3 mod 4 OR v2(n) >= 2."""
    predicted = (odd_part(n) % 4 == 3) or (v2(n) >= 2)
    actual = triple_is_integral(n)
    return (actual == predicted, "n=%d actual=%s predicted=%s" % (n, actual, predicted))
