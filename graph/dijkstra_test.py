from test import Test
from graph.dijkstra import dijkstra


@Test
def dijkstra_test_basic(ctx):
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
    
    actual = dijkstra(given, 'A')
    
    ctx.assertEqual(actual, expected)


@Test
def dijkstra_test_disconnected(ctx):
    given = {
        'A': [('B', 3)],
        'B': [],
        'C': [('D', 1)],
        'D': []
    }
    
    expected = {
        'A': 0, 
        'B': 3, 
        'C': float('inf'), 
        'D': float('inf')
    }
    
    actual = dijkstra(given, 'A')
    
    ctx.assertEqual(actual, expected)
