"""CryptoHack: Public-Key Cryptography / Modular Exponentiation (10 pts)
URL: https://cryptohack.org/courses/public-key/course_details/
"""

from __future__ import annotations


def main() -> None:
    flag = pow(101, 17, 22663)
    print(flag)


if __name__ == "__main__":
    main()
