"""CryptoHack: Public-Key Cryptography / Generators of Groups (20 pts)
URL: https://cryptohack.org/courses/public-key/course_details/
"""

from __future__ import annotations
from sympy import factorint

def main() -> None:
    p = 28151
    order = p-1
    factors = list(factorint(order))
    factorq = [order // q for q in factors]
    flag = -1

    for g in range(2, p):
        for q in factorq:
            if pow(g, q, p) != 1:
                if q == factorq[2]:
                    flag = g
                    break
            else:
                break

        if flag != -1:
            break

    print(flag)


if __name__ == "__main__":
    main()
