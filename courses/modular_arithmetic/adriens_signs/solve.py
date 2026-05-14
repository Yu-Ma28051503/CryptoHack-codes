"""CryptoHack: Modular Arithmetic / Adrien's Signs (80 pts)
URL: https://cryptohack.org/courses/modular/course_details/
"""

from __future__ import annotations
import ast

def main() -> None:
    p = 1007621497415251

    with open("output.txt", "r") as f:
        arr = f.read()

    # print(arr[0])
    ctxt = ast.literal_eval(arr.strip())
    # print(type(ctxt), len(ctxt))
    # print(ctxt[:3])
    init_flag = ctxt
    bits = ""

    for c in init_flag:
        if pow(c, (p-1)//2, p) == 1:
            bits += "1"
        else:
            bits += "0"

    n = int(bits, 2)
    flag = n.to_bytes((n.bit_length() + 7) // 8, byteorder='big')
    print(flag)

if __name__ == "__main__":
    main()
