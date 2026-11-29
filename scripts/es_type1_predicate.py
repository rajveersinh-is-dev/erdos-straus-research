"""Cycle 06 exact predicates: general modular type-1 identity for 4/n.

Claim N: for integer b >= 1 and integer n with n + b == 0 (mod 4b - 1), set
    x = b(n + b)/(4b - 1),   y = b*n,   z = n(n + b)/(4b - 1).
Then x, y, z are positive integers and 4/n = 1/x + 1/y + 1/z.

Only Python int arithmetic is used; no floating point in the decision path.

Predicates for exact_probe.py:

  es_type1_identity(k): decode b = 1 + (k mod 16), j = 1 + (k // 16),
      n = j(4b - 1) - b.  Every k >= 0 gives a valid (b, n) pair.
      This sweeps many residue families with one integer argument.

  es_type1_b3(n): the b = 3 family, i.e. n == 8 (mod 11).  Probe with
      start 8, step 11.  This family contains n = 1009.

Ordering x <= y <= z is NOT asserted: for b = 2, n = 5 the triple is
(2, 10, 5).  The claim is positivity and the exact identity only.
"""

MAX_B = 16


def check_pair(b, n):
    if b < 1 or n < 2:
        return (False, "domain: b >= 1, n >= 2")
    m = 4 * b - 1
    if (n + b) % m != 0:
        return (False, "n + b not divisible by 4b - 1")
    x = b * (n + b) // m
    y = b * n
    z = n * (n + b) // m
    if x <= 0 or y <= 0 or z <= 0:
        return (False, "nonpositive denominator")
    if 4 * x * y * z != n * (x * y + x * z + y * z):
        return (False, "identity failed")
    return (True, "b=%d,n=%d,x=%d,y=%d,z=%d" % (b, n, x, y, z))


def es_type1_identity(k):
    if k < 0:
        return (False, "domain: k >= 0")
    b = 1 + (k % MAX_B)
    j = 1 + (k // MAX_B)
    n = j * (4 * b - 1) - b
    return check_pair(b, n)


def es_type1_b3(n):
    if n < 2 or (n + 3) % 11 != 0:
        return (False, "domain: n >= 2 and n == 8 mod 11")
    return check_pair(3, n)


if __name__ == "__main__":
    for k in (0, 1, 2, 3, 16, 17, 32, 48):
        print("k=%d" % k, es_type1_identity(k))
    print("n=1009", es_type1_b3(1009))
