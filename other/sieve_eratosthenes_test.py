from test import Test
from other.sieve_eratosthenes import sieve_eratosthenes


@Test
def sieve_eratosthenes_test_zero(ctx):
    given = 0
    expected = []

    actual = sieve_eratosthenes(given)
    
    ctx.assertEqual(actual, expected)


@Test
def sieve_eratosthenes_test_one(ctx):
    given = 1
    expected = []

    actual = sieve_eratosthenes(given)
    
    ctx.assertEqual(actual, expected)


@Test
def sieve_eratosthenes_test_two(ctx):
    given = 2
    expected = [2]

    actual = sieve_eratosthenes(given)
    
    ctx.assertEqual(actual, expected)


@Test
def sieve_eratosthenes_test_ten(ctx):
    given = 10
    expected = [2, 3, 5, 7]

    actual = sieve_eratosthenes(given)
    
    ctx.assertEqual(actual, expected)


@Test
def sieve_eratosthenes_test_medium(ctx):
    given = 30
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    actual = sieve_eratosthenes(given)
    
    ctx.assertEqual(actual, expected)


@Test
def sieve_eratosthenes_test_large(ctx):
    given = 100
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

    actual = sieve_eratosthenes(given)
    
    ctx.assertEqual(actual, expected)


@Test
def sieve_eratosthenes_test_very_large(ctx):
    given = 500
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29,
                31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
                73, 79, 83, 89, 97, 101, 103, 107, 109, 113,
                127, 131, 137, 139, 149, 151, 157, 163, 167, 173,
                179, 181, 191, 193, 197, 199, 211, 223, 227, 229,
                233, 239, 241, 251, 257, 263, 269, 271, 277, 281,
                283, 293, 307, 311, 313, 317, 331, 337, 347, 349,
                353, 359, 367, 373, 379, 383, 389, 397, 401, 409,
                419, 421, 431, 433, 439, 443, 449, 457, 461, 463,
                467, 479, 487, 491, 499]

    actual = sieve_eratosthenes(given)
    
    ctx.assertEqual(actual, expected)
