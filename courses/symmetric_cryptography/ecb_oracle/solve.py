"""CryptoHack: Symmetric Cryptography / ECB Oracle (60 pts)
URL: https://cryptohack.org/courses/symmetric/course_details/
"""

from __future__ import annotations
import requests

def oracle(url: str, data: bytes) -> bytes:
    r = requests.get(url + data.hex() + "/")
    r.raise_for_status()
    return bytes.fromhex(r.json()["ciphertext"])


def main() -> None:
    url = "https://aes.cryptohack.org/ecb_oracle/encrypt/"
    known = b""

    while not known.endswith(b"}"):
        p = len(known)
        pad_len = 15 - (p % 16)
        if pad_len == 0:           # 空URLを避けるためブロック1個ぶん後ろにずらす
            pad_len = 16
        pad = b"A" * pad_len

        block_idx = (pad_len + p) // 16
        sl = slice(16 * block_idx, 16 * (block_idx + 1))

        target_block = oracle(url, pad)[sl]

        for i in range(0x100):
            guess_block = oracle(url, pad + known + bytes([i]))[sl]
            if guess_block == target_block:
                known += bytes([i])
                print(known)
                break
        else:
            print("> not found, give up")
            break

    print("FLAG:", known.decode())

if __name__ == "__main__":
    main()
