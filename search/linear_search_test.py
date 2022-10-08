from test import Test
from search.linear_search import linear_search


@Test
def linear_search_test_empty(ctx):
	given = [[], 42]
	expected = -1

	actual = linear_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def linear_search_test_found(ctx):
	given = [[95, 72, 31, 57, 103], 57]
	expected = 3

	actual = linear_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def linear_search_test_not_found(ctx):
	given = [[95, 72, 31, 57, 103], 42]
	expected = -1

	actual = linear_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def linear_search_test_negatives(ctx):
	given = [[-95, 72, -31, 57, -103], -31]
	expected = 2

	actual = linear_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def linear_search_test_first_occurance(ctx):
	given = [[95, 72, 31, 95, 103], 95]
	expected = 0

	actual = linear_search(*given)

	ctx.assertEqual(actual, expected)


@Test
def linear_search_test_last_position(ctx):
	given = [[95, 72, 31, 57, 103], 103]
	expected = 4

	actual = linear_search(*given)

	ctx.assertEqual(actual, expected)
