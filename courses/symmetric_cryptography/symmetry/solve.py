"""CryptoHack: Symmetric Cryptography / Symmetry (50 pts)
URL: https://cryptohack.org/courses/symmetric/course_details/
"""

from __future__ import annotations
import requests

URL = "https://aes.cryptohack.org/symmetry"


def get_encrypted_flag() -> tuple[bytes, bytes]:
    """IV と暗号化された flag を取得する。レスポンスは IV||ct の連結形式。"""
    r = requests.get(f"{URL}/encrypt_flag/")
    r.raise_for_status()
    raw = bytes.fromhex(r.json()["ciphertext"])
    return raw[:16], raw[16:]


def encrypt(plaintext: bytes, iv: bytes) -> bytes:
    """任意の平文と IV を渡して暗号化結果を貰う。"""
    r = requests.get(f"{URL}/encrypt/{plaintext.hex()}/{iv.hex()}/")
    r.raise_for_status()
    return bytes.fromhex(r.json()["ciphertext"])


def main() -> None:
    iv, ct = get_encrypted_flag()
    print("iv =", iv.hex())
    print("ct =", ct.hex())

    # TODO: ここで attack を組み立てる
    flag = b"crypto{TODO}"
    print("FLAG:", flag)


if __name__ == "__main__":
    main()
