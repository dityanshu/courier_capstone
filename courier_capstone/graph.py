"""graph.py - Phase 3a: customer graph + Dijkstra's shortest path.

Graph format: adjacency list  {node: [(neighbour, distance_km), ...]}  (node 0 = depot)
Dijkstra with a binary min-heap: O((V + E) log V).
"""
import heapq

INF = float("inf")


def dijkstra(graph, source):
    """Shortest distance from source to every node. Returns (dist, prev)."""
    dist = {node: INF for node in graph}
    prev = {node: None for node in graph}
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                      # stale heap entry
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, prev


def get_path(prev, target):
    """Rebuild node path from Dijkstra's predecessor map."""
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    return path[::-1]


def all_pairs_for(graph, nodes):
    """Run Dijkstra from each node in `nodes`; return {node: (dist, prev)}."""
    return {n: dijkstra(graph, n) for n in nodes}
