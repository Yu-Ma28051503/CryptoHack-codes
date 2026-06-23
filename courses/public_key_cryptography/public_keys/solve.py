"""CryptoHack: Public-Key Cryptography / Public Keys (15 pts)
URL: https://cryptohack.org/courses/public-key/course_details/
"""

from __future__ import annotations


def main() -> None:
    e = 0x10001
    p = 17
    q = 23
    N = p*q
    plain = 12
    flag = pow(plain, e, N)
    print(flag)


if __name__ == "__main__":
    main()
