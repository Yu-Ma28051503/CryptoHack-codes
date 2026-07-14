"""CryptoHack: Elliptic Curves / Curveball (100 pts)
URL: https://cryptohack.org/courses/elliptic/course_details/
"""

from __future__ import annotations
from fastecdsa.point import Point
from fastecdsa.curve import P256
from pwn import remote
import json

def main() -> None:
    n = P256.q
    G = Point(
        0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
        0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5,
        curve=P256
    )

    B = Point(
        0x3B827FF5E8EA151E6E51F8D0ABF08D90F571914A595891F9998A5BD49DFA3531,
        0xAB61705C502CA0F7AA127DEC096B2BBDC9BD3B4281808B3740C320810888592A,
        curve=P256
    )

    host = "www.bing.com"
    
    # 生成元Gを自由に決めれる
    # -> Q = g*d = B となる任意のg, dを決めれる
    # -> dを先に決めてgを決めれば簡単に決めれる
    # -> サーバー側でd = +-1は禁止されているので d = 2を選ぶ
    d = 2
    g = pow(d, -1, n) * B


    payload = {
        "private_key" : d,
        "host" : host,
        "curve" : "secp256r1",
        "generator" : [int(g.x), int(g.y)]
    }

    HOST = "socket.cryptohack.org"
    PORT = 13382
    io = remote(HOST, PORT)
    io.recvline()
    io.sendline(json.dumps(payload).encode())
    print(io.recvline().decode())

if __name__ == "__main__":
    main()
