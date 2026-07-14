"""CryptoHack: Elliptic Curves / Moving Problems (150 pts)
URL: https://cryptohack.org/courses/elliptic/course_details/
"""

import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

def decrypt_flag(shared_secret) -> bytes:
    iv = bytes.fromhex('eac58c26203c04f68d63dc2c58d79aca')
    ciphertext = bytes.fromhex(
        'bb9ecbd3662d0671fd222ccb07e27b5500f304e3621a6f8e9c815bc8e4e6ee6ebc718ce9ca115cb4e41acb90dbcabb0d'
    )

    sha1 = hashlib.sha1()
    sha1.update(str(shared_secret).encode("ascii"))
    key = sha1.digest()[:16]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    flag = unpad(cipher.decrypt(ciphertext), 16)

    return flag

def main() -> None:
    p = 1331169830894825846283645180581
    a = -35
    b = 98
    E = EllipticCurve(GF(p), [a, b])

    # output.txt の座標をそのまま使う(gens()[0] とは限らない)
    G  = E(479691812266187139164535778017, 568535594075310466177352868412)
    P1 = E(1110072782478160369250829345256, 800079550745409318906383650948)
    P2 = E(1290982289093010194550717223760, 762857612860564354370535420319)

    l = G.order()

    # MOV: GF(p^2) に拡大して Weil ペアリングで有限体 DLP に落とす
    k = 2
    Ee = E.base_extend(GF(p ** k))
    Ge = Ee(G)
    Pe = Ee(P1)

    # 補助点は l-torsion でないといけない → コファクター倍で射影する
    cof = Ee.order() // l

    # 補助点を取り直しながら DLP を解く
    # 有限体 DLP は Sage 汎用 BSGS だと遅いので PARI の fflog(index-calculus) を使う
    n_a = None
    while n_a is None:
        R = cof * Ee.random_point()
        if R.is_zero():
            continue
        alpha = Ge.weil_pairing(R, l)
        beta  = Pe.weil_pairing(R, l)
        if alpha == 1:
            continue
        try:
            n_a = int(pari.fflog(beta, alpha, l))
        except Exception:
            n_a = None

    assert n_a * G == P1
    S = (n_a * P2).xy()[0]

    flag = decrypt_flag(str(S))
    print(flag)


if __name__ == "__main__":
    main()
