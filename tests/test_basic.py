import primeverse as pv

def test_is_prime_small():
    primes = [2,3,5,7,11,13,17,19,23,29,31]
    for p in primes:
        assert pv.is_prime(p)
    for n in [0,1,4,6,8,9,10,12,15,21]:
        assert not pv.is_prime(n)

def test_factor_and_phi():
    n = 840
    assert pv.factor(n) == {2:3, 3:1, 5:1, 7:1}
    assert pv.phi(n) == 192
