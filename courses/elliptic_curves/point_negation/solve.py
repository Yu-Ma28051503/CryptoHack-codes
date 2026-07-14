"""CryptoHack: Elliptic Curves / Point Negation (10 pts)
URL: https://cryptohack.org/courses/elliptic/course_details/
"""

from __future__ import annotations


def main() -> None:
    p = 9739
    P_x, P_y = 8045, 6936
    Q = (P_x, (-P_y) % p)
    print(Q)


if __name__ == "__main__":
    main()
