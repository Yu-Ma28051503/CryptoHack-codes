"""CryptoHack: Symmetric Cryptography / Bean Counter (60 pts)
URL: https://cryptohack.org/courses/symmetric/course_details/
"""

from __future__ import annotations
from pathlib import Path
import requests

URL = "https://aes.cryptohack.org/bean_counter"
HERE = Path(__file__).parent


def get_encrypted_image() -> bytes:
    r = requests.get(f"{URL}/encrypt/")
    r.raise_for_status()
    return bytes.fromhex(r.json()["encrypted"])


def main() -> None:
    ct = get_encrypted_image()
    print(f"got {len(ct)} bytes")

    png_header = bytes.fromhex("89504E470D0A1A0A0000000D49484452")
    K = bytes(a ^ b for a, b in zip(ct[:16], png_header))
    png = bytearray()
    for i in range(0, len(ct), 16):
        block = ct[i:i+16]
        png += bytes(a^b for a, b in zip(block, K))

    enc_path = HERE / "beans.png"
    enc_path.write_bytes(png)
    print(f"saved encrypted image → {enc_path}")

    # TODO: keystream を復元して plain.png を作る
    flag = b"crypto{TODO}"
    print("FLAG:", flag)


if __name__ == "__main__":
    main()
