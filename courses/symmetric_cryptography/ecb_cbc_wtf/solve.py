"""CryptoHack: Symmetric Cryptography / ECB CBC WTF (55 pts)
URL: https://cryptohack.org/courses/symmetric/course_details/
"""

from __future__ import annotations
import requests

def oracle(url: str, data: bytes) -> bytes:
    r = requests.get(url + data.hex() + "/")
    r.raise_for_status()
    return bytes.fromhex(r.json())

def main() -> None:
    url = "https://aes.cryptohack.org/ecbcbcwtf/decrypt/"
    ciphertext = bytes.fromhex("a992e02994ab25c65e3a6e6dd3fa0b2084e54ccc55a21b61b47caad2c5329e58354abf82f360dc693b8c34d46c407d37")
    plaintext = bytes.fromhex("886d1cfc147dcedaafe4512bd141bdc6cae09959e0c45ef53d583158a6996015dbd13afc64c6445083238bf3e413bf25")

    FLAG_block1 = bytes(a ^ b for a, b in zip(ciphertext[:16], plaintext[16:32]))
    FLAG_block2 = bytes(a ^ b for a, b in zip(ciphertext[16:32], plaintext[32:48]))
    print(FLAG_block1.decode(), FLAG_block2.decode())


if __name__ == "__main__":
    main()
