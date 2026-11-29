"""Exact-integer exploration of the Erdos-Straus equation 4/n = 1/x + 1/y + 1/z.

This is a finite-check and pattern-discovery tool, not a proof.
Usage: python es_explore.py [N]   (default N=2000)
"""

import sys
from math import gcd


def find_solution(n):
    """Return one triple (x,y,z), x<=y<=z, positive, with 4xyz=n(xy+xz+yz), or None."""
    for x in range(n // 4 + 1, 3 * n // 4 + 1):
        A = 4 * x - n
        B = n * x
        g = gcd(A, B)
        a, b = A // g, B // g  # 4/n - 1/x = a/b in lowest terms
        y_lo = max(b // a + 1, x)
        y_hi = 2 * b // a + 1
        for y in range(y_lo, y_hi + 1):
            D = a * y - b
            if D <= 0:
                continue
            num = b * y
            if num % D == 0:
                z = num // D
                if z >= y:
                    return (x, y, z)
    return None


def all_solutions(n):
    """All sorted triples with x<=y<=z (not necessarily distinct)."""
    out = []
    for x in range(n // 4 + 1, 3 * n // 4 + 1):
        A = 4 * x - n
        B = n * x
        g = gcd(A, B)
        a, b = A // g, B // g
        y_lo = max(b // a + 1, x)
        y_hi = 2 * b // a + 1
        for y in range(y_lo, y_hi + 1):
            D = a * y - b
            if D <= 0:
                continue
            num = b * y
            if num % D == 0:
                z = num // D
                if z >= y:
                    out.append((x, y, z))
    return out


def identity_checks(n):
    """Check explicit polynomial identities against exact solution search."""
    results = {}
    # n = 3 mod 4: 4/n = 1/((n+1)/4) + 1/(n(n+1)/4)
    if n % 4 == 3:
        a = (n + 1) // 4
        b = n * (n + 1) // 4
        # two-term identity padded to three terms by splitting 1/a into 1/(2a)+1/(2a)
        results["n=3 mod 4"] = (2 * a, 2 * a, b)
    # n = 2 mod 3: 4/n = 1/n + 1/((n+1)/3) + 1/(n(n+1)/3)
    if n % 3 == 2:
        results["n=2 mod 3"] = (n, (n + 1) // 3, n * (n + 1) // 3)
    # derived here: n = 4 mod 6 -> 1/n + 1/((n+2)/3) + 1/(n(n+2)/6)
    if n % 6 == 4:
        results["n=4 mod 6 (derived, even n)"] = (n, (n + 2) // 3, n * (n + 2) // 6)
    return results


def valid(n, triple):
    x, y, z = triple
    return 4 * x * y * z == n * (x * y + x * z + y * z)


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    failures = []
    worst = (0, None)
    identity_failures = []
    for n in range(2, N + 1):
        t = find_solution(n)
        if t is None or not valid(n, t):
            failures.append((n, t))
        elif t[2] > worst[0]:
            worst = (t[2], (n, t))
        for label, tr in identity_checks(n).items():
            if not valid(n, tr):
                identity_failures.append((n, label, tr))

    print(f"verified_range=2..{N}")
    print(f"failures={len(failures)}")
    if failures:
        print("first_failures=", failures[:10])
    print(f"identity_check_failures={len(identity_failures)}")
    if identity_failures:
        print("first_identity_failures=", identity_failures[:10])
    print("largest_z_seen=", worst)

    # Compare distinct-solution counts with OEIS A073101 values quoted in the literature.
    oeis = {3: 1, 4: 1, 5: 2, 6: 5, 7: 5, 8: 6, 9: 4, 10: 9,
            11: 7, 12: 15, 13: 4, 14: 14, 15: 33, 16: 22, 17: 4, 18: 21, 19: 9}
    mismatches = []
    for n, expected in oeis.items():
        distinct = [t for t in all_solutions(n) if len(set(t)) == 3]
        if len(distinct) != expected:
            mismatches.append((n, expected, len(distinct)))
    print("oeis_A073101_mismatches=", mismatches)

    # Explore primes in the residue classes left uncovered by Mordell-style identities mod 840.
    uncovered = (1, 121, 169, 289, 361, 529)
    sample = []
    for n in range(2, N + 1):
        if n % 840 in uncovered:
            t = find_solution(n)
            sample.append((n, n % 840, t))
    print("uncovered_class_sample_count=", len(sample))
    print("first_uncovered_class_examples=", sample[:12])

    # Search the derived family over small parameters; report residue conditions actually observed.
    # Family: 4/n = 1/n + 1/((n+u)/v) + 1/(w*n*(n+u)/v) for v | (n+u), w | v... checked exactly.
    found = []
    for u in range(1, 7):
        for v in range(1, 13):
            for w in range(1, 13):
                hits = []
                for n in range(2, min(N, 600) + 1):
                    if (n + u) % v:
                        continue
                    den3 = w * n * (n + u) // v
                    if w * n * (n + u) % v:
                        continue
                    tr = (n, (n + u) // v, den3)
                    if den3 > 0 and valid(n, tr):
                        hits.append(n)
                if len(hits) >= 5:
                    found.append((u, v, w, hits[:6]))
    print("derived_family_hits(u,v,w,first_n)=", found[:20])


if __name__ == "__main__":
    main()
