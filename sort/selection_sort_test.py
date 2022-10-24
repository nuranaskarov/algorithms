from test import Test
from sort.selection_sort import selection_sort
from random import sample


@Test
def selection_sort_test_empty(ctx):
    given = []
    expected = []

    selection_sort(given)

    ctx.assertEqual(given, expected)


@Test
def selection_sort_test_single(ctx):
    given = [1]
    expected = [1]

    selection_sort(given)

    ctx.assertEqual(given, expected)


@Test
def selection_sort_test_sorted(ctx):
    given = [1, 2, 3, 4, 5]
    expected = [1, 2, 3, 4, 5]

    selection_sort(given)

    ctx.assertEqual(given, expected)


@Test
def selection_sort_test_random(ctx):
    given = [2, 4, 1, 5, 3]
    expected = [1, 2, 3, 4, 5]

    selection_sort(given)

    ctx.assertEqual(given, expected)


@Test
def selection_sort_test_reversed(ctx):
    given = [5, 4, 3, 2, 1]
    expected = [1, 2, 3, 4, 5]

    selection_sort(given)

    ctx.assertEqual(given, expected)


@Test
def selection_sort_test_negatives(ctx):
    given = [0, -2, 5, -1, 3]
    expected = [-2, -1, 0, 3, 5]

    selection_sort(given)

    ctx.assertEqual(given, expected)


@Test
def selection_sort_test_duplicates(ctx):
    given = [5, 5, 4, 2, 2, 3, 1]
    expected = [1, 2, 2, 3, 4, 5, 5]

    selection_sort(given)

    ctx.assertEqual(given, expected)


@Test
def selection_sort_test_large_random(ctx):
    sequence_size = 1_000
    sequence = range(sequence_size)

    given = sample(sequence, sequence_size)
    expected = list(sequence)

    selection_sort(given)

    ctx.assertEqual(given, expected)


@Test
def selection_sort_test_large_sorted(ctx):
    sequence_size = 1_000

    given = list(range(sequence_size))
    expected = given

    selection_sort(given)

    ctx.assertEqual(given, expected)
