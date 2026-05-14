"""CryptoHack: Introduction / Favourite byte (20 pts)
URL: https://cryptohack.org/courses/intro/course_details/
"""

from __future__ import annotations


def main() -> None:
    problem = "73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d"

    p = bytes.fromhex(problem)

    for k in range(0xff):
        b = p[0] ^ k
        if b == ord('c'):
            flag = bytes(b ^ k for b in p)
            break

    print(flag)


if __name__ == "__main__":
    main()
