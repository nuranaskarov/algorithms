from test import Test
from other.trial_division import trial_division


@Test
def trial_division_test_one(ctx):
    given = 1
    expected = [1]

    actual = trial_division(given)
    
    ctx.assertEqual(actual, expected)


@Test
def trial_division_test_small(ctx):
    given = 7
    expected = [1, 7]

    actual = trial_division(given)
    
    ctx.assertEqual(actual, expected)


@Test
def trial_division_test_medium(ctx):
    given = 360
    expected = [1, 2, 2, 2, 3, 3, 5]

    actual = trial_division(given)
    
    ctx.assertEqual(actual, expected)


@Test
def trial_division_test_large(ctx):
    given = 2305567963945518424753102147331756070
    expected = [1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 
                31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 
                73, 79, 83, 89, 97]
    
    actual = trial_division(given)
    
    ctx.assertEqual(actual, expected)


@Test
def trial_division_test_very_large(ctx):
    given = 124846525121166472890127769845656706959834701767553316679575342375728606681436245953703527478773456698735316531921607496638484885416740029028542605893861455745313937474271661656548230159065196413238268640890
    expected = [1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29,
                31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
                73, 79, 83, 89, 97, 101, 103, 107, 109, 113,
                127, 131, 137, 139, 149, 151, 157, 163, 167, 173,
                179, 181, 191, 193, 197, 199, 211, 223, 227, 229,
                233, 239, 241, 251, 257, 263, 269, 271, 277, 281,
                283, 293, 307, 311, 313, 317, 331, 337, 347, 349,
                353, 359, 367, 373, 379, 383, 389, 397, 401, 409,
                419, 421, 431, 433, 439, 443, 449, 457, 461, 463,
                467, 479, 487, 491, 499]

    actual = trial_division(given)
    
    ctx.assertEqual(actual, expected)
