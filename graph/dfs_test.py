from test import Test
from graph.dfs import dfs


@Test
def dfs_test_basic(ctx):
    given = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['E'],
        'D': [],
        'E': []
    }

    expected = ['A', 'C', 'E', 'B', 'D']

    actual = dfs(given, 'A')

    ctx.assertEqual(actual, expected)


@Test
def dfs_test_cycle(ctx):
    given = {
        'A': ['B'],
        'B': ['C'],
        'C': ['A']
    }
    
    expected = ['A', 'B', 'C']
    
    actual = dfs(given, 'A')
    
    ctx.assertEqual(actual, expected)
