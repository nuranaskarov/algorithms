# Algorithm: Sieve of Eratosthenes
# Complexity: Θ(n * log(log(n)))
# Author: Nuran Askarov


from math import sqrt 


def sieve_eratosthenes(limit):
    if limit < 2:
        return []

    table = [True] * (limit + 1)
    table[0] = False 
    table[1] = False

    for n in range(2, int(sqrt(limit)) + 1):
        if table[n]:
            for k in range(n * n, limit + 1, n):
                table[k] = False

    primes = []
    for n in range(2, limit + 1):
        if table[n]:
            primes.append(n)

    return primes
