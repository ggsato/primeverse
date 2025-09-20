"""
Primeverse — Structured Chaos

Folding chaos into a universe of primes.
"""
from .primes import is_prime, is_prime_det64, primes, factor
from .nt import phi, tau, sigma, mobius, carmichael

class IntN(int):
    """Small helper class so you can write pv.int(840).phi()."""
    def factor(self):
        return factor(int(self))

    def phi(self):
        return phi(int(self))

def int(n:int) -> "IntN":
    return IntN(n)

__all__ = [
    "is_prime","primes","factor",
    "phi","tau","sigma","mobius","carmichael",
    "IntN","int",
]
