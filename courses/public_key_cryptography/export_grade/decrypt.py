import hashlib

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
from sympy.ntheory.residue_ntheory import discrete_log


def is_pkcs7_padded(message: bytes) -> bool:
    padding = message[-message[-1]:]
    return all(padding[i] == len(padding) for i in range(len(padding)))


def decrypt_flag(shared_secret: int, iv_hex: str, ct_hex: str) -> str:
    key = hashlib.sha1(str(shared_secret).encode("ascii")).digest()[:16]
    iv = bytes.fromhex(iv_hex)
    ct = bytes.fromhex(ct_hex)
    pt = AES.new(key, AES.MODE_CBC, iv).decrypt(ct)
    if is_pkcs7_padded(pt):
        return unpad(pt, 16).decode("ascii")
    return pt.decode("ascii")


p = int("0xde26ab651b92a129", 16)
g = int("0x2", 16)
A = int("0x9fdaf242fb231a73", 16)
B = int("0x9ffb9ae3ba9d66c0", 16)
iv = "f2a68efd09368a26ab9b420b8618e0a8"
ciphertext = "57df88e6e3ae367e0f72232b86bdeb5b9afcb679cd13c422fe313d46f9a88d6a"

a = discrete_log(p, A, g)
b = discrete_log(p, B, g)

assert A == pow(g, a, p)
assert B == pow(g, b, p)

shared_secret = pow(g, a * b, p)
print(decrypt_flag(shared_secret, iv, ciphertext))
