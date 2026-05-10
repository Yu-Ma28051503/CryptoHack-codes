from __future__ import annotations

from math import gcd


def egcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def modinv(a: int, m: int) -> int:
    g, x, _ = egcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} has no inverse modulo {m}")
    return x % m


def crt(residues: list[int], moduli: list[int]) -> int:
    """中国剰余定理。moduli は互いに素である前提。"""
    assert len(residues) == len(moduli)
    M = 1
    for m in moduli:
        M *= m
    x = 0
    for r, m in zip(residues, moduli):
        Mi = M // m
        x += r * Mi * modinv(Mi, m)
    return x % M


__all__ = ["egcd", "gcd", "modinv", "crt"]
