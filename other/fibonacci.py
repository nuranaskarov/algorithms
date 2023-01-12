# Algorithm: Fibonacci
# Complexity: Θ(n)
# Author: Nuran Askarov


def fibonacci(n):
    cache = {}
    return _compute(n, cache)


def _compute(n, cache):
    if n <= 1:
        return n

    if n in cache:
        return cache[n]

    elem = _compute(n - 1, cache) + _compute(n - 2, cache)
    
    cache[n] = elem

    return elem
