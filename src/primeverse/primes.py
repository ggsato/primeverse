from math import isqrt
import random

# --- Miller-Rabin primality ---
# Deterministic bases for 64-bit integers
_MR_BASES_64 = (2, 3, 5, 7, 11, 13, 17)
_MR_DET64_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)

def _miller_rabin(n:int, bases=_MR_BASES_64) -> bool:
    if n < 2:
        return False
    small_primes = [2,3,5,7,11,13,17,19,23,29]
    for p in small_primes:
        if n % p == 0:
            return n == p
    # write n-1 = d * 2^s
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True

def is_prime(n:int) -> bool:
    return _miller_rabin(n)

def is_prime_det64(n: int) -> bool:
    return _miller_rabin(n, _MR_DET64_BASES)

# --- simple sieve for generating primes up to limit ---
def primes(limit:int):
    if limit < 2:
        return []
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            step = p
            start = p * p
            sieve[start:limit+1:step] = b"\x00" * (((limit - start) // step) + 1)
    return [i for i, v in enumerate(sieve) if v]

# --- Pollard Rho (compact) for factoring 64-bit-ish integers ---
def _rho(n:int) -> int:
    if n % 2 == 0:
        return 2
    if is_prime(n):
        return n
    while True:
        c = random.randrange(1, n-1)
        f = lambda x: (x*x + c) % n
        x, y, d = 2, 2, 1
        while d == 1:
            x = f(x)
            y = f(f(y))
            d = gcd(abs(x - y), n)
        if d != n:
            return d

def gcd(a:int, b:int) -> int:
    while b:
        a, b = b, a % b
    return abs(a)

def _factor_recursive(n:int, acc:dict):
    if n == 1:
        return
    if is_prime(n):
        acc[n] = acc.get(n, 0) + 1
    else:
        d = _rho(n)
        _factor_recursive(d, acc)
        _factor_recursive(n // d, acc)

def factor(n:int) -> dict[int,int]:
    if n < 0:
        n = -n
    acc: dict[int,int] = {}
    _factor_recursive(n, acc)
    return dict(sorted(acc.items()))
