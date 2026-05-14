"""CryptoHack: Introduction / You either know, XOR you don't (30 pts)
URL: https://cryptohack.org/courses/intro/course_details/
"""

from __future__ import annotations
from itertools import cycle

def main() -> None:
    problem = "0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104"
    flag_header = b"crypto{1"
    header_length = len(flag_header)
    #print(header_length)

    p = bytes.fromhex(problem)

    # 先頭をXORして繰り返しを見つける
    xord = bytes(p[i] ^ flag_header[i] for i in range(header_length))
    print(xord)
    print(chr(p[header_length] ^ ord('y')))
    print(chr(p[len(p)-1] ^ ord('}')))

    # myXORkey
    key = b"myXORkey"
    flag = bytes(c ^ k for c, k in zip(p, cycle(key)))
    print(flag)


if __name__ == "__main__":
    main()
