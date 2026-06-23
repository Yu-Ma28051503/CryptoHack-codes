"""CryptoHack: Public-Key Cryptography / Salty (20 pts)
URL: https://cryptohack.org/courses/public-key/course_details/
"""

from __future__ import annotations
from Crypto.Util.number import long_to_bytes

def main() -> None:
    ct = 44981230718212183604274785925793145442655465025264554046028251311164494127485

    flag = long_to_bytes(ct)
    print(flag)


if __name__ == "__main__":
    main()
