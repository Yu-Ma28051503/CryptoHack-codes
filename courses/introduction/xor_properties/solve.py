"""CryptoHack: Introduction / XOR Properties (15 pts)
URL: https://cryptohack.org/courses/intro/course_details/
"""

from __future__ import annotations
from Crypto.Util.number import bytes_to_long, long_to_bytes

def main() -> None:
    KEY1 = "a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313"
    # KEY2xorKEY1 = 37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e
    KEY2xorKEY3 = "c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1"
    FLAGxorKEY1xorKEY3xorKEY2 = "04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf"

    k1 = bytes_to_long(bytes.fromhex(KEY1))
    k2xor3 = bytes_to_long(bytes.fromhex(KEY2xorKEY3))
    key = k1 ^ k2xor3
    flag = bytes_to_long(bytes.fromhex(FLAGxorKEY1xorKEY3xorKEY2)) ^ key
    print(long_to_bytes(flag))


if __name__ == "__main__":
    main()
