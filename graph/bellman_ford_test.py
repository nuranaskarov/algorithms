from test import Test
from graph.bellman_ford import bellman_ford


@Test
def bellman_ford_test_basic(ctx):
    given = {
        'A': [('B', 5), ('C', 2)],
        'B': [('D', 1)],
        'C': [('D', 1)],
        'D': []
    }
    
    expected = {
        'A': 0, 
        'B': 5, 
        'C': 2, 
        'D': 3
    }
    
    actual = bellman_ford(given, 'A')
    
    ctx.assertEqual(actual, expected)


@Test
def bellman_ford_test_negative_weight(ctx):
    given = {
        'A': [('B', 4), ('C', 2)],
        'B': [('D', -2)],
        'C': [('D', 1)],
        'D': []
    }
    
    expected = {
        'A': 0, 
        'B': 4, 
        'C': 2, 
        'D': 2
    }
    
    actual = bellman_ford(given, 'A')
    
    ctx.assertEqual(actual, expected)


@Test
def bellman_ford_test_negative_cycle_throws_error(ctx):
    given = {
        'A': [('B', 1)],
        'B': [('C', -2)],
        'C': [('A', -2)]
    }

    ctx.assertRaises(ValueError, lambda: bellman_ford(given, 'A'))
