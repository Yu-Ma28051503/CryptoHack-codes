"""CryptoHack: Elliptic Curves / Curves and Logs (40 pts)
URL: https://cryptohack.org/courses/elliptic/course_details/
"""

from __future__ import annotations

from hashlib import sha1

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
    G = ECPoint(1804, 5368)
    Qa = ECPoint(815, 3190)
    nb = 1829

    # 共有秘密 S = nb * Qa
    S = Qa.scalar_multi(nb, a, p)
    print(f"shared secret S = {S}")

    # x 座標(10進文字列)を SHA1 でハッシュしたものがフラグ
    key = sha1(str(S.x).encode()).hexdigest()
    print(f"crypto{{{key}}}")


if __name__ == "__main__":
    main()
