"""CryptoHack: Elliptic Curves / Scalar Multiplication (35 pts)
URL: https://cryptohack.org/courses/elliptic/course_details/
"""

from __future__ import annotations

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


def main() -> None:
    a = 497
    b = 1768
    p = 9739
    X = ECPoint(5323, 5438)
    X1337 = ECPoint(1089, 6931)
    P = ECPoint(2339, 2213)

    assert X.scalar_multi(1337, a, p) == X1337
    print("[OK] 1337 * X")

    # 本問: Q = 7863 * P
    Q = P.scalar_multi(7863, a, p)
    print(f"crypto{{{Q.x},{Q.y}}}")

if __name__ == "__main__":
    main()
