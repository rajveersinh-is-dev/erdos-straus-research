"""Exact predicates for two explicit Erdos-Straus residue-class identities.

Claim A (n = 3 mod 4): with a=(n+1)/4, b=n(n+1)/4, the triple
    (x,y,z) = (2a, 2a, b)
satisfies 4xyz = n(xy+xz+yz).

Claim B (n = 2 mod 3): the triple
    (x,y,z) = (n, (n+1)/3, n(n+1)/3)
satisfies the same equation.

Both use only Python int; no floating point. These are classical families,
checked for correctness only; no novelty is claimed.
"""


def _valid(n, t):
    x, y, z = t
    return 4 * x * y * z == n * (x * y + x * z + y * z)


def identity_3_mod_4(n):
    """Domain: integer n >= 3 with n % 4 == 3."""
    if n % 4 != 3:
        return (False, "outside domain n=3 mod 4")
    a = (n + 1) // 4
    b = n * (n + 1) // 4
    t = (2 * a, 2 * a, b)
    return (_valid(n, t), f"triple={t}")


def identity_2_mod_3(n):
    """Domain: integer n >= 2 with n % 3 == 2."""
    if n % 3 != 2:
        return (False, "outside domain n=2 mod 3")
    t = (n, (n + 1) // 3, n * (n + 1) // 3)
    return (_valid(n, t), f"triple={t}")
