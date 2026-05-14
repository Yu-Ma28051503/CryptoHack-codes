"""CryptoHack: Modular Arithmetic / Modular Square Root (35 pts)
URL: https://cryptohack.org/courses/modular/course_details/
"""

from __future__ import annotations
import ast
from sympy.ntheory.residue_ntheory import sqrt_mod

def tonelli_shanks(a, p):
    if pow(a, (p-1)//2, p) != 1:
        raise ValueError("a is not QR mod p")

    if p % 4 == 3:
        return pow(a, (p+1)//4, p)

    # p - 1 = Q * 2^S
    Q, S = p-1, 0

    while Q % 2 == 0:
        Q //= 2
        S += 1

    # 非平方剰余zを探す
    z = 2

    while pow(z, (p-1)//2, p) != p-1:
        z += 1

    M = S
    c = pow(z, Q, p)
    t = pow(a, Q, p)
    R = pow(a, (Q+1)//2, p)

    while True:
        if t == 1:
            return R

        i, tmp = 0, t

        while tmp != 1:
            tmp = pow(tmp, 2, p)
            i += 1

        b = pow(c, 1 << (M-i-1), p)
        M = i
        c = pow(b, 2, p)
        t = (t * c) % p
        R = (R * b) % p

def main() -> None:
    with open("output.txt") as f:
        content = f.read()

    for line in content.strip().splitlines():
        if line.startswith("a ="):
            a = ast.literal_eval(line.split("=", 1)[1].strip())
        elif line.startswith("p ="):
            p = ast.literal_eval(line.split("=", 1)[1].strip())

    print("a = ", a)
    print("p = ", p)

    r = sqrt_mod(a, p)
    print("r = ", min(r, p-r))

    R = tonelli_shanks(a, p)
    print("R = ", R)


if __name__ == "__main__":
    main()
