"""CryptoHack: Introduction / Hex (5 pts)
URL: https://cryptohack.org/courses/intro/course_details/
"""

from __future__ import annotations


def main() -> None:
    problem = "63727970746f7b596f755f77696c6c5f62655f776f726b696e675f776974685f6865785f737472696e67735f615f6c6f747d"

    flag = bytes.fromhex(problem)
    print(flag)


if __name__ == "__main__":
    main()
