from __future__ import annotations


def xor(a: bytes, b: bytes) -> bytes:
    if len(a) == len(b):
        return bytes(x ^ y for x, y in zip(a, b))
    longer, shorter = (a, b) if len(a) >= len(b) else (b, a)
    return bytes(x ^ shorter[i % len(shorter)] for i, x in enumerate(longer))


def int_to_bytes(n: int) -> bytes:
    return n.to_bytes((n.bit_length() + 7) // 8, "big")


def bytes_to_int(b: bytes) -> int:
    return int.from_bytes(b, "big")
