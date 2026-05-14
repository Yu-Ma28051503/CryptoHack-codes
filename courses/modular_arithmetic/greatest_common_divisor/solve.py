"""CryptoHack: Modular Arithmetic / Greatest Common Divisor (15 pts)
URL: https://cryptohack.org/courses/modular/course_details/
"""

from __future__ import annotations

def gcd(x, y):
    if y == 0:
        return x
    else:
        return gcd(y, x%y)

def main() -> None:
    a = 66528
    b = 52928

    flag = gcd(a, b)
    print(flag)


if __name__ == "__main__":
    main()
