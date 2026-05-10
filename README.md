# CryptoHack-codes

[CryptoHack](https://cryptohack.org/) の writeup と solve スクリプト置き場。

## セットアップ

```bash
uv sync
```

## 使い方

新しい問題に取り掛かるときは `_template/` を該当カテゴリにコピーする:

```bash
cp -r _template courses/general/xor/<challenge_name>
uv run python courses/general/xor/<challenge_name>/solve.py
```

共通処理は `utils/` にまとめてあり、各 `solve.py` から import できる:

```python
from utils.bytes_ops import xor, bytes_to_int, int_to_bytes
from utils.number import modinv, crt
```

## ディレクトリ構成

```
courses/        CryptoHack の各コース (introduction, general, rsa, ...)
challenges/     コース外の単発チャレンジ
utils/          共通ユーティリティ
_template/      新規問題の雛形 (solve.py + NOTES.md)
```

## ルール

- フラグ (`crypto{...}`) はコミットしない。NOTES.md には書かず、ローカルで確認するに留める。
- 配布された `flag.txt` などは `.gitignore` 済み。
- 解いた問題には `NOTES.md` に手法と学びを残す (将来の自分のため)。

## 進捗

| Course | Done / Total |
|---|---|
| Introduction | 0 / - |
| General | 0 / - |
| Mathematics | 0 / - |
| Symmetric Ciphers | 0 / - |
| RSA | 0 / - |
| Diffie-Hellman | 0 / - |
| Elliptic Curves | 0 / - |
