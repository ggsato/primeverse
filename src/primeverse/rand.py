import random
from .primes import is_prime

def random_prime(bits:int=32) -> int:
    """Return a random odd number of given bit-size until prime is found (Miller-Rabin)."""
    if bits < 2:
        raise ValueError("bits must be >= 2")
    while True:
        n = random.getrandbits(bits) | 1 | (1 << (bits-1))
        if is_prime(n):
            return n
