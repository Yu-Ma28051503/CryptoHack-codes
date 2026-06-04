"""CryptoHack: Symmetric Cryptography / Passwords as Keys (50 pts)
URL: https://cryptohack.org/courses/symmetric/course_details/
"""

from __future__ import annotations
from Crypto.Cipher import AES
import hashlib

def decrypt(key_list):
    ciphertext = "c92b7734070205bdf6c0087a751466ec13ae15e6f1bcdd3f3a535ec0f4bbae66"
    ctxt = bytes.fromhex(ciphertext)

    for key in key_list:
#        k = bytes.fromhex(key)
        cipher = AES.new(key, AES.MODE_ECB)
        try:
            decrypted = cipher.decrypt(ctxt)
        except ValueError as e:
            print("error: ", str(e))

        if b"crypto" == decrypted[:6]:
            print("key :", key.hex())
        else:
            pass

def main() -> None:
    word_file = "/usr/share/dict/words"
    with open(word_file) as f:
        words = [hashlib.md5(w.strip().encode()).digest() for w in f]
    #print(len(words))    
    
    decrypt(words)

if __name__ == "__main__":
    main()
