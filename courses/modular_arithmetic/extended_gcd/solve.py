"""CryptoHack: Modular Arithmetic / Extended GCD (20 pts)
URL: https://cryptohack.org/courses/modular/course_details/
"""

from __future__ import annotations

def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a%b)

# a*x + b*y = gcd(a, b)
def ext_gcd(a, b):
    if b == 0:
        return a, 1, 0

    d, y, x = ext_gcd(b, a%b)
    y -= a//b * x

    return d, x, y

def main() -> None:
    p = 26513
    q = 32321

    print(ext_gcd(p, q))

if __name__ == "__main__":
    main()
