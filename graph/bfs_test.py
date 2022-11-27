from test import Test
from graph.bfs import bfs


@Test
def bfs_test_basic(ctx):
    given = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['E'],
        'D': [],
        'E': []
    }

    expected = ['A', 'B', 'C', 'D', 'E']

    actual = bfs(given, 'A')

    ctx.assertEqual(actual, expected)


@Test
def bfs_test_cycle(ctx):
    given = {
        'A': ['B'],
        'B': ['C'],
        'C': ['A']
    }
    
    expected = ['A', 'B', 'C']
    
    actual = bfs(given, 'A')
    
    ctx.assertEqual(actual, expected)
