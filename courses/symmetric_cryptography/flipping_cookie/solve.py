"""CryptoHack: Symmetric Cryptography / Flipping Cookie (60 pts)
URL: https://cryptohack.org/courses/symmetric/course_details/
"""

from __future__ import annotations
import requests

URL = "https://aes.cryptohack.org/flipping_cookie"


def get_cookie() -> bytes:
    r = requests.get(f"{URL}/get_cookie/")
    r.raise_for_status()
    return bytes.fromhex(r.json()["cookie"])


def check_admin(ct: bytes, iv: bytes) -> dict:
    r = requests.get(f"{URL}/check_admin/{ct.hex()}/{iv.hex()}/")
    r.raise_for_status()
    return r.json()


def main() -> None:
    enc_cookie = get_cookie()
    iv = enc_cookie[:16]
    ct = enc_cookie[16:]
    print("orig iv =", iv.hex())

    correct_block = b"admin=False;expi"
    fake_block    = b"admin=True;;expi"
    delta   = bytes(a ^ b for a, b in zip(correct_block, fake_block))
    fake_iv = bytes(a ^ b for a, b in zip(iv, delta))
    print("fake iv =", fake_iv.hex())

    print(check_admin(ct, fake_iv))


if __name__ == "__main__":
    main()
