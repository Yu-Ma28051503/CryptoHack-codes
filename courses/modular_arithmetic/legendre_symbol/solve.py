"""CryptoHack: Modular Arithmetic / Legendre Symbol (35 pts)
URL: https://cryptohack.org/courses/modular/course_details/
"""

from __future__ import annotations
import ast

def main() -> None:
    with open("output_legendre_simbol.txt") as f:
        content = f.read()
        print(content)

    for line in content.strip().splitlines():
        if line.startswith("p ="):
            p = ast.literal_eval(line.split("=", 1)[1].strip())
        elif line.startswith("ints ="):
            ints = ast.literal_eval(line.split("=", 1)[1].strip())

    print(p)
    print(ints)

    for a in ints:
        if pow(a, (p-1)//2, p) == 1:
            qr = a
            break

    r = pow(qr, (p+1)//4, p)
    print("flag = ", max(r, p-r))


if __name__ == "__main__":
    main()
