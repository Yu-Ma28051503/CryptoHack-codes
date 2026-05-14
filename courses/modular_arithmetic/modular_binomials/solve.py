"""CryptoHack: Modular Arithmetic / Modular Binomials (80 pts)
URL: https://cryptohack.org/courses/modular/course_details/
"""

from __future__ import annotations
import ast
from math import gcd

def main() -> None:
    with open("data.txt", "r") as f:
        datas = f.read()

    for line in datas.strip().splitlines():
        if line.startswith("N ="):
            N = ast.literal_eval(line.split("=", 1)[1].strip())
        elif line.startswith("e1 ="):
            e1 = ast.literal_eval(line.split("=", 1)[1].strip())
        elif line.startswith("e2 ="):
            e2 = ast.literal_eval(line.split("=", 1)[1].strip())
        elif line.startswith("c1 ="):
            c1 = ast.literal_eval(line.split("=", 1)[1].strip())
        elif line.startswith("c2 ="):
            c2 = ast.literal_eval(line.split("=", 1)[1].strip())

    # print(N, e1, e2, c1, c2)

    K = (pow(7, e1*e2, N) * pow(c1, e2, N) - pow(3, e1*e2, N) * pow(c2, e1, N)) % N
    p = gcd(N, K)
    q = N // p

    assert p*q == N
    print(f"crypto{{{p},{q}}}")

if __name__ == "__main__":
    main()
