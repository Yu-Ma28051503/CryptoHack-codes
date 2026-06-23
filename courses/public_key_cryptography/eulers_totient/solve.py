"""CryptoHack: Public-Key Cryptography / Euler's Totient (20 pts)
URL: https://cryptohack.org/courses/public-key/course_details/
"""

from __future__ import annotations


def main() -> None:
    p = 857504083339712752489993810777
    q = 1029224947942998075080348647219
    phi = (p-1)*(q-1)
    flag = phi
    print(flag)


if __name__ == "__main__":
    main()
