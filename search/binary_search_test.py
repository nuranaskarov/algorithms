from test import Test
from search.binary_search import binary_search


@Test
def binary_search_test_empty(ctx):
	given = [[], 42]
	expected = -1

	actual = binary_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def binary_search_test_found(ctx):
	given = [[31, 57, 72, 95, 103], 57]
	expected = 1

	actual = binary_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def binary_search_test_not_found(ctx):
	given = [[31, 57, 72, 95, 103], 42]
	expected = -1

	actual = binary_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def binary_search_test_negatives(ctx):
	given = [[-103, -95, -31, 57, 72], -31]
	expected = 2

	actual = binary_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def binary_search_test_first_occurance(ctx):
	given = [[31, 31, 57, 72, 95, 103], 31]
	expected = 0

	actual = binary_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def binary_search_test_last_position(ctx):
	given = [[31, 57, 72, 95, 103], 103]
	expected = 4

	actual = binary_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def binary_search_test_undefined_behaviour(ctx):
	given = [[100, 50, 200, 30, 60], 30]
	expected = -1

	actual = binary_search(*given)

	ctx.assertEqual(actual, expected)
