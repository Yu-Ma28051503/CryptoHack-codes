"""CryptoHack: Public-Key Cryptography / RSA Decryption (20 pts)
URL: https://cryptohack.org/courses/public-key/course_details/
"""

from __future__ import annotations


def main() -> None:
    p = 857504083339712752489993810777
    q = 1029224947942998075080348647219
    N = p*q
    e = 0x10001
    phi = (p-1)*(q-1)
    d = pow(e, -1, phi)
    c = 77578995801157823671636298847186723593814843845525223303932
    
    flag = pow(c, d, N)
    print(flag)


if __name__ == "__main__":
    main()
