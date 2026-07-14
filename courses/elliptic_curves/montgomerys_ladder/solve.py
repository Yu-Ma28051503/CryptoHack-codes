"""CryptoHack: Elliptic Curves / Montgomery's Ladder (40 pts)
URL: https://cryptohack.org/courses/elliptic/course_details/
"""

from __future__ import annotations


def sqrt_mod(a: int, p: int) -> int:
    """p ≡ 5 (mod 8) 用の平方根 (Atkin)"""
    a %= p
    v = pow(2 * a, (p - 5) // 8, p)
    i = (2 * a * v * v) % p        # i は sqrt(-1) に相当
    return (a * v * (i - 1)) % p

class ECPoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, ECPoint):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

    def __repr__(self):
        return "O" if self.is_ideal() else f"({self.x}, {self.y})"

    @classmethod
    def ideal(cls):
        return cls(None, None)

    def is_ideal(self) -> bool:
        return self.x is None

    def scalar_multi(self, n: int, a: int, p: int):
        Q = self
        R = ECPoint.ideal()

        while n > 0:
            if n%2 == 1:
                R = point_addition(R, Q, a, p)

            Q = point_addition(Q, Q, a, p)
            n = n // 2

        return R

def point_addition(P: ECPoint, Q: ECPoint, a: int, p: int) -> ECPoint:
    if P.is_ideal():
        return Q

    elif Q.is_ideal():
        return P

    if P.x == Q.x and (P.y + Q.y) % p == 0:
        return ECPoint(None, None)
    
    if P.x == Q.x:
        l = ((3*P.x*P.x + a) * pow(2*P.y, -1, p)) % p
    else:
        l = ((Q.y - P.y) * pow(Q.x - P.x, -1, p)) % p
    
    x = (l*l - P.x - Q.x) % p
    y = (l*(P.x - x) - P.y) % p

    return ECPoint(x, y)

def point_addition_for_montgomery_curve(P: ECPoint, Q:ECPoint, a: int, b: int, p: int):
    alpha = ((Q.y - P.y) * pow(Q.x - P.x, -1, p)) % p
    x = (b*(alpha**2) - a - P.x - Q.x) % p
    y = (alpha * (P.x - x) - P.y) % p

    return ECPoint(x, y)

def point_doubling_for_montgomery_curve(P: ECPoint, a: int, b: int, p: int):
    alpha = ((3*(P.x**2) + 2*a*P.x + 1) * pow(2*b*P.y, -1, p)) % p
    x = (b*(alpha**2) - a - 2*P.x) % p
    y = (alpha*(P.x - x) - P.y) % p

    return ECPoint(x, y)

def scalar_multi_for_montgomery(P: ECPoint, n: int, a: int, b: int, p: int):
    R = ECPoint.ideal()
    Q = P

    while n > 0:
        if n & 1:
            if R.is_ideal():
                R = Q
            else:
                R = point_addition_for_montgomery_curve(R, Q, a, b, p)

        Q = point_doubling_for_montgomery_curve(Q, a, b, p)
        n >>= 1

    return R


def main() -> None:
    a = 486662
    b = 1
    p = (1 << 255) - 19
    Gx = 9
    n = 0x1337c0decafe

    rhs = (Gx**3 + a*Gx**2 + Gx) % p
    Gy = sqrt_mod(rhs, p)
    assert (Gy*Gy - rhs) % p == 0      # G が曲線上にあるか検証
    G = ECPoint(Gx, Gy)
    
    R = scalar_multi_for_montgomery(G, n, a, b, p)
    print(f"crypto{{{R.x}}}")


if __name__ == "__main__":
    main()
