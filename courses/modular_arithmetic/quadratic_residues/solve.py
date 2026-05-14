"""CryptoHack: Modular Arithmetic / Quadratic Residues (25 pts)
URL: https://cryptohack.org/courses/modular/course_details/
"""

from __future__ import annotations


def main() -> None:
    p = 29
    x6  = []
    x11 = []
    x14 = []
    
    for i in range(1, p-1):
        a2 = i**2 % p
        if a2 == 6:
            x6.append(i)
        elif a2 == 11:
            x11.append(i)
        elif a2 == 14:
            x14.append(i)

        print(f"{i}: {a2}")
    
    print(x6)
    print(x11)
    print(x14)

if __name__ == "__main__":
    main()
