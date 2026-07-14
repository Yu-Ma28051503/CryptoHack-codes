"""CryptoHack: Elliptic Curves / ProSign 3 (100 pts)
URL: https://cryptohack.org/courses/elliptic/course_details/
"""

from __future__ import annotations
from Crypto.Util.number import bytes_to_long, long_to_bytes
from ecdsa.ecdsa import Public_key, Private_key, Signature, generator_192
from pwn import remote
import json
import hashlib

def main() -> None:
    g = generator_192
    N = g.order()

    HOST = "socket.cryptohack.org"
    PORT = 13381
    io = remote(HOST, PORT)
    io.recvline()  # あいさつ文を読み飛ばす

    # sign
    payload = {
        "option": "sign_time"
    }

    io.sendline(json.dumps(payload).encode())
    signed = json.loads(io.recvline().decode())
    current = signed["msg"]
    r = int(signed["r"], 16)
    s = int(signed["s"], 16)

    # 秘密鍵dの計算
    hsh = bytes_to_long(hashlib.sha1(current.encode()).digest())

    ## kを総当たり
    k = None
    for kk in range(1, 60):
        if (kk * g).x() % N == r:
            k = kk
            break
    assert k is not None

    d = (pow(r, -1, N) * (s*k - hsh)) % N

    ## "unlock"の署名生成
    msg = "unlock"
    pubkey = Public_key(g, g * d)
    privkey = Private_key(pubkey, d)
    h_unlock = bytes_to_long(hashlib.sha1(msg.encode()).digest())
    sig = privkey.sign(h_unlock, 12345)

    # verify and get flag
    payload = {
        "option": "verify",
        "msg": msg,
        "r": hex(sig.r),
        "s": hex(sig.s)
    }

    io.sendline(json.dumps(payload).encode())
    print(io.recvline().decode())

if __name__ == "__main__":
    main()
