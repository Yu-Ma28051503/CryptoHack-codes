"""CryptoHack: Introduction / Bytes and Big Integers (10 pts)
URL: https://cryptohack.org/courses/intro/course_details/
"""

from __future__ import annotations
from Crypto.Util.number import *

def main() -> None:
    problem = 11515195063862318899931685488813747395775516287289682636499965282714637259206269

    flag = long_to_bytes(problem)
    print(flag)


if __name__ == "__main__":
    main()
