"""CryptoHack: Modular Arithmetic / Chinese Remainder Theorem (40 pts)
URL: https://cryptohack.org/courses/modular/course_details/
"""

from __future__ import annotations
#from utils import crt as utils_crt
from sympy.ntheory.modular import crt as sympy_crt

def main() -> None:
    r = [2, 3, 5]
    n = [5, 11, 17]

#    a = utils_crt(r, n)
#    print("utils's crt: ", a)

    x, M = sympy_crt(n, r)
    print("sympy's crt: ", int(x))

if __name__ == "__main__":
    main()

