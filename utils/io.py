from __future__ import annotations

import json
import socket
from contextlib import contextmanager


@contextmanager
def tcp(host: str, port: int, timeout: float = 10.0):
    """CryptoHack の `nc socket.cryptohack.org <port>` 形式のチャレンジ用。"""
    sock = socket.create_connection((host, port), timeout=timeout)
    try:
        yield sock
    finally:
        sock.close()


def recv_until(sock: socket.socket, terminator: bytes = b"\n") -> bytes:
    buf = b""
    while not buf.endswith(terminator):
        chunk = sock.recv(1)
        if not chunk:
            break
        buf += chunk
    return buf


def send_json(sock: socket.socket, payload: dict) -> None:
    sock.sendall((json.dumps(payload) + "\n").encode())
