import heapq
import math


def build_graph_from_edges(_edges):
    graph = {}
    for u, v, weight in _edges:
        graph.setdefault(u, []).append((v, weight))
        graph.setdefault(v, []).append((u, weight))
    return graph


def dijkstra_shortest_path(g, start):
    if start not in g:
        return {}

    dist = {node: math.inf for node in g}
    prev = {node: None for node in g}
    dist[start] = 0
    pq = [(0, start)]
    visited = set()

    while pq:
        cur_dist, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)

        for v, weight in g.get(u, []):
            if v not in dist:
                dist[v] = math.inf
                prev[v] = None
            if v in visited:
                continue
            new_dist = cur_dist + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(pq, (new_dist, v))

    return {node: [dist[node], prev[node]] for node in dist}


def print_path(start, end, memo):
    if start == end:
        return start
    if end not in memo or memo[end][1] is None:
        return f"<no path from {start} to {end}>"
    return f"{print_path(start, memo[end][1], memo)} -> {end}"


def format_analysis(start, end, memo, graph):
    nodes = []
    curr = end
    while curr is not None and curr != start:
        nodes.append(curr)
        curr = memo.get(curr, [math.inf, None])[1]
    if curr != start:
        return "shortest path: <no path>\nshortest distance is: inf"

    nodes.append(start)
    nodes.reverse()

    weights = {}
    for u, neighbors in graph.items():
        for v, w in neighbors:
            weights[(u, v)] = w

    lines = [f"shortest path: {' -> '.join(nodes)}", "analysis:"]
    for u, v in zip(nodes, nodes[1:]):
        w = weights.get((u, v), weights.get((v, u), "?"))
        lines.append(f"{u}->{v}({w})")
    lines.append(f"shortest distance is: {memo[end][0]}")
    return "\n".join(lines)
