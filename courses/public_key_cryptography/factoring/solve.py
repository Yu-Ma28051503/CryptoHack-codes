"""CryptoHack: Public-Key Cryptography / Factoring (15 pts)
URL: https://cryptohack.org/courses/public-key/course_details/
"""

from __future__ import annotations
from sympy import factorint

def main() -> None:
    n = 510143758735509025530880200653196460532653147
    flag = factorint(n)
    print(flag)


if __name__ == "__main__":
    main()
