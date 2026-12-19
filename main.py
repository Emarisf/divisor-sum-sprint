#!/usr/bin/env python3
"""Divisor Sum Sprint: exact sigma(X) for X < 2^62.

Trial division by small primes, deterministic Miller-Rabin for < 2^64,
and Pollard-Brent rho with batched gcd for hard composites.
"""
import os
import sys
from math import gcd, isqrt

# Sieve small primes up to 1000.
def _small_primes(limit=1000):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(limit + 1) if sieve[i]]

SMALL = _small_primes()
# Deterministic Miller-Rabin bases for n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic for n < 2^64.

    Caller guarantees n has no prime factor <= 1000, so any composite
    n here exceeds 1000**2.
    """
    if n < 1_000_000:
        return n >= 2
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    """Return a nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    _gcd = gcd
    attempt = 0
    while True:
        # Deterministic retry ladder: (c, seed) = (1,2), (2,3), (3,5), ...
        # covers inputs where x^2+1 from 2 collapses to gcd == n.
        c = 1 + attempt
        y = 2 + attempt
        attempt += 1
        r = 1
        q = 1
        g = 1
        # Small batch: gcd is C-fast, and a large batch overshoots the
        # collision by up to m wasted steps per factor found.
        m = 32
        while g == 1 and r <= 1 << 22:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                step = m if r - k > m else r - k
                for _ in range(step):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = _gcd(q, n)
                k += m
            r <<= 1
        if g == 1:
            continue  # pathological run; next polynomial
        if g == n:
            # Backtrack one step at a time from ys.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = _gcd(x - ys, n)
            if g == n:
                continue
        return g


def factorize(n, out):
    """Add prime exponents of n into dict out."""
    v = n
    # Strip small factors once; every divisor of the remainder inherits
    # "no prime factor <= 1000", so subproblems never re-trial-divide.
    for p in SMALL:
        if p * p > v:
            break
        if v % p == 0:
            e = 0
            while v % p == 0:
                v //= p
                e += 1
            out[p] = out.get(p, 0) + e
            if v == 1:
                return
    stack = [v]
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            out[v] = out.get(v, 0) + 1
            continue
        # Perfect squares (incl. prime squares near 2^62) split instantly
        # instead of costing a full rho search for the root.
        root = isqrt(v)
        if root * root == v:
            stack.append(root)
            stack.append(root)
            continue
        # Odd prime powers p**3 / p**5 with p > 1000 (higher exponents
        # would force p <= 1000, already stripped; even exponents are
        # squares, handled above). Float root only seeds the search;
        # exact pow() verifies, so rounding can never corrupt a result.
        for k in (3, 5):
            root = round(v ** (1.0 / k))
            while pow(root + 1, k) <= v:
                root += 1
            while pow(root, k) > v:
                root -= 1
            if root > 1 and pow(root, k) == v:
                stack.extend([root] * k)
                break
        else:
            d = pollard_brent(v)
            stack.append(d)
            stack.append(v // d)
            continue
        continue
        d = pollard_brent(v)
        stack.append(d)
        stack.append(v // d)


def sigma(n):
    if n == 1:
        return 1
    fac = {}
    factorize(n, fac)
    result = 1
    for p, e in fac.items():
        result *= (pow(p, e + 1) - 1) // (p - 1)
    return result


def solve_text(text):
    nums = list(map(int, text.split()))
    if not nums:
        return ""
    count = nums[0]
    xs = nums[1:1 + count]
    cache = {}
    lines = []
    for x in xs:
        v = cache.get(x)
        if v is None:
            v = sigma(x)
            cache[x] = v
        lines.append(str(v))
    return "\n".join(lines) + ("\n" if lines else "")


def main():
    in_dir = "/input"
    if os.path.isdir(in_dir):
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
        if names:
            name = sorted(names)[0]
            with open(os.path.join(in_dir, name), "rb") as fh:
                text = fh.read().decode()
            os.makedirs("/output", exist_ok=True)
            out_name = name[:-3] + ".out"
            with open(os.path.join("/output", out_name), "w") as fh:
                fh.write(solve_text(text))
            return
    sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
