# Modular Binomials

- URL: https://cryptohack.org/courses/modular/course_details/
- Category / Points: Mathematics - Brainteasers Part 1 / 80
- Date solved:

## Problem

N = p*q
c1 = (2*p + 3*q)^e1 mod N
c2 = (5*p + 7*q)^e2 mod N

## Approach

c1を二項定理で展開すると、
C(e1, k) * (2p)^k * (3q)^{e1 - k}
となる。
ここでkは、0 <= k <= e1
の値を取る。
kが1以上e1未満の時(1 <= k <= e1-k)、必ずp*qが含まれる。
これはNで割り切れるので0となり、k = 0とk = e1の項、つまり端の項のみが残る。
c1、c2それぞれを展開すると、

c1 = (2p)^e1 + (3q)^e1 mod N
c2 = (5p)^e2 + (7q)^e2 mod N

となる。
ここでテクニックを使う。
**mod N で見るのではなく、mod p で見る**とpが含まれている項が0となり、

c1 = (3q)^e1 mod p
c2 = (7q)^e2 mod p

となり、qだけの式ができる。
連立方程式の要領でqを消す(線型結合)。

7^{e1e2} * c1^e2 = 3^{e1e2} * 7^{e1e2} * q^{e1e2} mod p
3^{e1e2} * c2^e1 = 3^{e1e2} * 7^{e1e2} * q^{e1e2} mod p

2式を引くと右辺が0になるので、整数Kを用いて、
K = 7^{e1e2} * c1^e2 - 3^{e1e2} * c2^e1

これを与えられている数値で計算するとKが得られる。
Kはpの倍数になっている。
Nもpの倍数である。
これらからGCDでpを得ることができる。


## Lessons
