"""CryptoHack: Modular Arithmetic / Modular Inverting (25 pts)
URL: https://cryptohack.org/courses/modular/course_details/
"""

from __future__ import annotations


def main() -> None:
    for d in range(1, 100):
        if (3*d % 13) == 1:
            print(f'd = {d}')
            break

if __name__ == "__main__":
    main()
