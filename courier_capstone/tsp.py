"""tsp.py - Phase 3b: delivery route using NEAREST-NEIGHBOUR TSP approximation.

Starts at the depot, repeatedly drives to the closest unvisited delivery stop
(distance = Dijkstra shortest path), then returns to the depot.
Time O(k^2) for k stops (after the Dijkstra runs). Not optimal, but fast and
typically within ~25% of the optimal tour.
"""
from graph import all_pairs_for, get_path


def nearest_neighbor_route(graph, depot, stops):
    """Return (ordered stop list incl. depot at both ends, total_km, full_road_path)."""
    stops = list(dict.fromkeys(stops))                    # unique, keep order
    sp = all_pairs_for(graph, [depot] + stops)            # Dijkstra from every needed node

    route, unvisited, current, total = [depot], set(stops), depot, 0
    while unvisited:
        nxt = min(unvisited, key=lambda s: sp[current][0][s])   # nearest unvisited
        total += sp[current][0][nxt]
        route.append(nxt)
        unvisited.remove(nxt)
        current = nxt
    total += sp[current][0][depot]                        # return to depot
    route.append(depot)

    # expand into the actual road path through intermediate nodes
    full_path = [depot]
    for a, b in zip(route, route[1:]):
        full_path += get_path(sp[a][1], b)[1:]
    return route, total, full_path
