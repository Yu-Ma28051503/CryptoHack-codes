"""CryptoHack: Modular Arithmetic / Modular Arithmetic 1 (20 pts)
URL: https://cryptohack.org/courses/modular/course_details/
"""

from __future__ import annotations


def main() -> None:
    x = 11 % 6
    y = 8146798528947 % 17

    print(min(x, y))


if __name__ == "__main__":
    main()
