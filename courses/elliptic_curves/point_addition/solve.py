"""CryptoHack: Elliptic Curves / Point Addition (30 pts)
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
    X = ECPoint(5274, 2841)
    Y = ECPoint(8669, 740)
    XpY = ECPoint(1024, 4440)
    XpX = ECPoint(7284,2107)
    P = ECPoint(493, 5564)
    Q = ECPoint(1539, 4742)
    R = ECPoint(4403, 5202)

    # check
    assert point_addition(X, Y, a, p) == XpY
    print("[OK] X + Y")
    
    assert point_addition(X, X, a, p) == XpX
    print("[OK] X + X")

    S = point_addition(P, P, a, p)
    S = point_addition(S, Q, a, p)
    S = point_addition(S, R, a, p)
    print(S)


if __name__ == "__main__":
    main()
