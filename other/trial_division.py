# Algorithm: Trial Division
# Complexity: Θ(√n)
# Author: Nuran Askarov


def trial_division(n):
    factors = [1]
    divisor = 2

    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1

    if n > 1:
        factors.append(n)

    return factors
