"""CryptoHack: Introduction / Base64 (10 pts)
URL: https://cryptohack.org/courses/intro/course_details/
"""

from __future__ import annotations
import base64

def main() -> None:
    problem = "72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf"

    flag = base64.b64encode(bytes.fromhex(problem))
    print(flag.decode("utf-8"))


if __name__ == "__main__":
    main()
