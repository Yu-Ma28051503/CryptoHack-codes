"""CryptoHack: Elliptic Curves / Smooth Criminal (60 pts)
URL: https://cryptohack.org/courses/elliptic/course_details/
"""

from __future__ import annotations

from Crypto.Cipher import AES
from Crypto.Util.number import inverse
from Crypto.Util.Padding import pad, unpad
import hashlib

O = None  # 無限遠点

def inv_mod(x, p):
    return pow(x % p, -1, p)

def point_add(P, Q, a, p):
    """
    楕円曲線 y^2 = x^3 + ax + b mod p 上の点加算。
    b は加算には不要。
    無限遠点は None で表す。
    """
    if P is O:
        return Q
    if Q is O:
        return P

    x1, y1 = P
    x2, y2 = Q

    # P + (-P) = O
    if x1 == x2 and (y1 + y2) % p == 0:
        return O

    if P == Q:
        # 接線の傾き
        lam = ((3 * x1 * x1 + a) * inv_mod(2 * y1, p)) % p
    else:
        # 2点を通る直線の傾き
        lam = ((y2 - y1) * inv_mod(x2 - x1, p)) % p

    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p

    return (x3, y3)

def scalar_mul(k, P, a, p):
    """
    kP を double-and-add で計算。
    """
    R = O
    Q = P

    while k > 0:
        if k & 1:
            R = point_add(R, Q, a, p)
        Q = point_add(Q, Q, a, p)
        k >>= 1

    return R

def point_order(P, curve_order, factorization, a, p):
    """
    点 P の位数 ord(P) を求める。

    Parameters
    ----------
    P : tuple[int, int] | None
        楕円曲線上の点
    curve_order : int
        曲線全体の位数 #E(F_p)
    factorization : list[tuple[int, int]]
        curve_order の素因数分解。
        例: [(2, 2), (3, 7), (139, 1)]
    a : int
        曲線 y^2 = x^3 + ax + b の a
    p : int
        有限体 F_p の素数 p

    Returns
    -------
    int
        点 P の位数
    """
    if P is O:
        return 1

    n = curve_order

    for q, e in factorization:
        for _ in range(e):
            if n % q != 0:
                break

            candidate = n // q

            if scalar_mul(candidate, P, a, p) is O:
                n = candidate
            else:
                break

    return n

import math

O = None

def point_neg(P, p):
    """
    楕円曲線上の点 P の逆元 -P を返す。
    """
    if P is O:
        return O

    x, y = P
    return (x, (-y) % p)


def discrete_log_bsgs(G, Q, r, a, p):
    """
    Baby-step Giant-step により Q = xG を解く。
    
    探索範囲は 0 <= x < r。
    G の位数が r であることを想定する。
    """
    m = math.isqrt(r) + 1

    # Baby step:
    # table[jG] = j
    table = {}
    T = O

    for j in range(m):
        table[T] = j
        T = point_add(T, G, a, p)

    # Giant step:
    # Q - i(mG) を作り、baby step table にあるか探す
    mG = scalar_mul(m, G, a, p)
    neg_mG = point_neg(mG, p)

    gamma = Q

    for i in range(m + 1):
        if gamma in table:
            j = table[gamma]
            x = i * m + j

            if x < r:
                return x

        gamma = point_add(gamma, neg_mG, a, p)

    raise ValueError("discrete log not found")

def crt(residues, moduli):
    """
    中国剰余定理。
    
    x ≡ residues[i] mod moduli[i]
    をすべて満たす x を返す。
    
    moduli は互いに素であることを想定。
    """
    x = 0
    M = 1

    for m in moduli:
        M *= m

    for ai, mi in zip(residues, moduli):
        Mi = M // mi
        inv = pow(Mi, -1, mi)
        x += ai * Mi * inv

    return x % M

def factor_with_primes(N, primes):
    """
    素数候補リストを使って N の実際の素因数分解を求める。
    (曲線全体の分解ではなく、G の位数 N の分解が必要なため)
    """
    facs = []
    for q in primes:
        e = 0
        while N % q == 0:
            N //= q
            e += 1
        if e:
            facs.append((q, e))
    assert N == 1, f"未知の素因数が残っています: {N}"
    return facs

def pohlig_hellman(G, Q, N, factors, a, p):
    # 本来はここでGの位数を計算
    # N = order(G)

    residues = []
    moduli   = []

    for q, e in factors:
        r = q**e

        G_r = scalar_mul(N // r, G, a, p)
        Q_r = scalar_mul(N // r, Q, a, p)

        ar = discrete_log_bsgs(G_r, Q_r, r, a, p)
        residues.append(ar)
        moduli.append(r)

    return crt(residues, moduli)

def decrypt_flag(shared_secret: int, iv, encrypted_flag):
    sha1 = hashlib.sha1()
    sha1.update(str(shared_secret).encode('ascii'))
    key = sha1.digest()[:16]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    flag = unpad(cipher.decrypt(encrypted_flag), 16).decode('utf-8')

    return flag


def main() -> None:
    # Define the curve
    p = 310717010502520989590157367261876774703
    a = 2
    b = 3

    # Generator
    g_x = 179210853392303317793440285562762725654
    g_y = 105268671499942631758568591033409611165
    G = (g_x, g_y)

    # Bob's public key
    b_x = 272640099140026426377756188075937988094
    b_y = 51062462309521034358726608268084433317
    B = (b_x, b_y)

    # Alice's public key
    pub_x = 280810182131414898730378982766101210916
    pub_y = 291506490768054478159835604632710368904
    A = (pub_x, pub_y)

    iv = bytes.fromhex('07e2628b590095a5e332d397b8a59aa7')
    ciphertext = bytes.fromhex('8220b7c47b36777a737f5ef9caa2814cf20c1c1ef496ec21a9b4833da24a008d0870d3ac3a6ad80065c138a2ed6136af')

    # Pohlig-Hellman法で乱数nを求める
    # 曲線の位数は既知としている
    factorization = [
        (2, 2),
        (3, 7),
        (139, 1),
        (165229, 1),
        (31850531, 1),
        (270778799, 1),
        (179317983307, 1),
    ]

    # Gの位数を求める
    curve_order = 1
    for q, e in factorization:
        curve_order *= q**e
    N = point_order(G, curve_order, factorization, a, p)
    print("ord(G) =", N)

    # pohlig_hellman には「G の位数 N」の分解を渡す(曲線全体とは cofactor 分ずれる)
    factors_N = factor_with_primes(N, [q for q, _ in factorization])

    # A = n*G を解いて Alice の秘密 n を求め、Bob の公開鍵 B に掛ける
    n = pohlig_hellman(G, A, N, factors_N, a, p)
    S = scalar_mul(n, B, a, p)
    shared_secret = S[0]

    flag = decrypt_flag(shared_secret, iv, ciphertext)
    print(flag)


if __name__ == "__main__":
    main()
