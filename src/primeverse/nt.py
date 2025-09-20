from math import prod, gcd
from .primes import factor

def phi(n:int) -> int:
    if n == 0:
        return 0
    f = factor(n)
    result = n
    for p in f:
        result = result // p * (p - 1)
    return result

def tau(n:int) -> int:
    if n == 0:
        return 0
    f = factor(n)
    t = 1
    for e in f.values():
        t *= (e + 1)
    return t

def sigma(n:int) -> int:
    if n == 0:
        return 0
    f = factor(n)
    s = 1
    for p, e in f.items():
        s *= (p**(e+1) - 1) // (p - 1)
    return s

def mobius(n:int) -> int:
    if n == 0:
        return 0
    f = factor(n)
    for e in f.values():
        if e > 1:
            return 0
    return -1 if (len(f) % 2) else 1

def carmichael(n:int) -> int:
    # Carmichael function λ(n) via prime powers and lcm
    from math import lcm
    if n == 0:
        return 0
    f = factor(n)
    lambdas = []
    for p, e in f.items():
        if p == 2 and e >= 3:
            lambdas.append(2**(e-2))
        else:
            lambdas.append((p-1) * (p**(e-1)))
    out = 1
    for v in lambdas:
        out = lcm(out, v)
    return out
