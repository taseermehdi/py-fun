from .shortest_path import (
    build_graph_from_edges,
    dijkstra_shortest_path,
    format_analysis,
    print_path,
)


def main():
    g = build_graph_from_edges((
        ('A', 'B', 2), ('A', 'D', 8),
        ('B', 'D', 5), ('B', 'E', 6),
        ('C', 'E', 9), ('C', 'F', 3),
        ('D', 'E', 3), ('D', 'F', 2),
        ('E', 'F', 1),
    ))
    g2 = build_graph_from_edges((
        ('A', 'B', 3), ('A', 'D', 4), ('A', 'S', 7),
        ('B', 'D', 4), ('B', 'H', 1), ('B', 'S', 2),
        ('C', 'L', 2), ('C', 'S', 3),
        ('D', 'F', 5),
        ('E', 'G', 2), ('C', 'K', 5),
        ('F', 'H', 3),
        ('G', 'H', 2),
        ('I', 'J', 6), ('I', 'K', 4), ('I', 'L', 4),
        ('J', 'K', 4), ('J', 'L', 4),
    ))

    memo_g2 = dijkstra_shortest_path(g2, 'S')
    print(format_analysis('S', 'E', memo_g2, g2))
    print()

    memo_g = dijkstra_shortest_path(g, 'A')
    print(format_analysis('A', 'C', memo_g, g))
