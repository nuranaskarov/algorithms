from test import Test
from other.fibonacci import fibonacci


@Test
def fibonacci_test_zero(ctx):
    given = 0
    expected = 0

    actual = fibonacci(given)
    
    ctx.assertEqual(actual, expected)


@Test
def fibonacci_test_one(ctx):
    given = 1
    expected = 1

    actual = fibonacci(given)
    
    ctx.assertEqual(actual, expected)


@Test
def fibonacci_test_small(ctx):
    given = 5
    expected = 5
    
    actual = fibonacci(given)
    
    ctx.assertEqual(actual, expected)


@Test
def fibonacci_test_medium(ctx):
    given = 10
    expected = 55
    
    actual = fibonacci(given)
    
    ctx.assertEqual(actual, expected)


@Test
def fibonacci_test_large(ctx):
    given = 60
    expected = 1548008755920
    
    actual = fibonacci(given)
    
    ctx.assertEqual(actual, expected)


@Test
def fibonacci_test_very_large(ctx):
    given = 250
    expected = 7896325826131730509282738943634332893686268675876375
    
    actual = fibonacci(given)
    
    ctx.assertEqual(actual, expected)


@Test
def fibonacci_test_mega_large(ctx):
    given = 500
    expected = 139423224561697880139724382870407283950070256587697307264108962948325571622863290691557658876222521294125
    
    actual = fibonacci(given)
    
    ctx.assertEqual(actual, expected)
