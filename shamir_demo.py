#!/usr/bin/env python3
"""
HealthSovereign: threshold key-splitting demo (educational).

Shows the idea behind split key custody: a 256-bit key is divided into N shares
so that any K of them rebuild it, while fewer than K reveal nothing useful.

NOT production code. It has not been reviewed or hardened. A real deployment
should use an audited implementation and hardware-protected storage for shares.

Run:  python3 demo/shamir_demo.py
Needs Python 3.8+ and no third-party packages.
"""
import hashlib
import secrets
from itertools import combinations

# A prime larger than any 256-bit secret (2**521 - 1 is a Mersenne prime).
PRIME = 2**521 - 1


def _eval_poly(coeffs, x):
    """Evaluate a polynomial (coeffs[0] is the secret) at x, modulo PRIME."""
    result = 0
    for c in reversed(coeffs):
        result = (result * x + c) % PRIME
    return result


def split(secret: int, n: int, k: int):
    """Split `secret` into n shares; any k rebuild it."""
    if not (1 < k <= n):
        raise ValueError("need 1 < k <= n")
    coeffs = [secret] + [secrets.randbelow(PRIME) for _ in range(k - 1)]
    return [(x, _eval_poly(coeffs, x)) for x in range(1, n + 1)]


def combine(shares):
    """Rebuild the secret from shares using Lagrange interpolation at x = 0."""
    secret = 0
    for i, (xi, yi) in enumerate(shares):
        num, den = 1, 1
        for j, (xj, _) in enumerate(shares):
            if i != j:
                num = (num * -xj) % PRIME
                den = (den * (xi - xj)) % PRIME
        secret = (secret + yi * num * pow(den, -1, PRIME)) % PRIME
    return secret


def fingerprint(value: int) -> str:
    """Short hash so we can compare keys without printing them."""
    return hashlib.sha256(value.to_bytes(66, "big")).hexdigest()[:12]


def main():
    n, k = 5, 3
    holders = ["Council member A", "Council member B", "Council member C",
               "SRHIN", "Independent party"]

    key = int.from_bytes(secrets.token_bytes(32), "big")
    print(f"Master key fingerprint: {fingerprint(key)}")

    shares = split(key, n, k)
    print(f"\nSplit into {n} shares. Any {k} can rebuild the key.\n")
    for (x, _), holder in zip(shares, holders):
        print(f"  share {x} -> {holder}")

    print("\n--- Release approved: three holders cooperate ---")
    chosen = [shares[0], shares[3], shares[4]]
    rebuilt = combine(chosen)
    print(f"Rebuilt fingerprint: {fingerprint(rebuilt)}  match: {rebuilt == key}")
    assert rebuilt == key

    print("\n--- Every combination of 3 works ---")
    ok = all(combine(list(c)) == key for c in combinations(shares, k))
    print(f"All {len(list(combinations(shares, k)))} combinations rebuild the key: {ok}")
    assert ok

    print("\n--- Only two holders (or the operator alone) cannot ---")
    wrong = combine(shares[:2])
    print(f"Two shares give fingerprint: {fingerprint(wrong)}  match: {wrong == key}")
    assert wrong != key

    print("\nNext step in the real design: use the rebuilt key to unlock a")
    print("per-dataset key, release data for a limited time, and log the event.")


if __name__ == "__main__":
    main()
