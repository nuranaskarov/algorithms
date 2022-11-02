from test import Test
from sort.insertion_sort import insertion_sort
from random import sample


@Test
def insertion_sort_test_empty(ctx):
    given = []
    expected = []

    insertion_sort(given)

    ctx.assertEqual(given, expected)


@Test
def insertion_sort_test_single(ctx):
    given = [1]
    expected = [1]

    insertion_sort(given)

    ctx.assertEqual(given, expected)


@Test
def insertion_sort_test_sorted(ctx):
    given = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]

    insertion_sort(given)

    ctx.assertEqual(given, expected)


@Test
def insertion_sort_test_random(ctx):
    given = [2, 4, 1, 5, 3]
    expected = [1, 2, 3, 4, 5]

    insertion_sort(given)

    ctx.assertEqual(given, expected)


@Test
def insertion_sort_test_reversed(ctx):
    given = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]

    insertion_sort(given)

    ctx.assertEqual(given, expected)


@Test
def insertion_sort_test_negatives(ctx):
    given = [0, -2, 5, -1, 3]
    expected = [-2, -1, 0, 3, 5]

    insertion_sort(given)

    ctx.assertEqual(given, expected)


@Test
def insertion_sort_test_duplicates(ctx):
    given = [5, 5, 4, 2, 2, 3, 1]
    expected = [1, 2, 2, 3, 4, 5, 5]

    insertion_sort(given)

    ctx.assertEqual(given, expected)


@Test
def insertion_sort_test_large_random(ctx):
    sequence_size = 500
    sequence = range(sequence_size)

    given = sample(sequence, sequence_size)
    expected = list(sequence)

    insertion_sort(given)

    ctx.assertEqual(given, expected)


@Test
def insertion_sort_test_large_sorted(ctx):
    sequence_size = 500

    given = list(range(sequence_size))
    expected = given

    insertion_sort(given)

    ctx.assertEqual(given, expected)
