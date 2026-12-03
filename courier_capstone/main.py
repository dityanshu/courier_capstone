"""main.py - End-to-end demo: sort -> knapsack -> Dijkstra -> nearest-neighbour TSP."""
from parcel import generate_parcels, generate_graph
from sorting import merge_sort
from knapsack import knapsack, print_dp_table
from graph import dijkstra, get_path
from tsp import nearest_neighbor_route

NUM_NODES = 12          # node 0 = depot, 1..11 = customers
NUM_PARCELS = 10
VAN_CAPACITY = 40       # kg


def banner(text):
    print("\n" + "=" * 68 + f"\n  {text}\n" + "=" * 68)


def main():
    parcels = generate_parcels(NUM_PARCELS, NUM_NODES)
    graph = generate_graph(NUM_NODES)

    banner("INPUT: Parcels (unsorted)")
    for p in parcels:
        print("  ", p)

    # ---- Phase 2a: sorting
    banner("PHASE 2a: Merge Sort by deadline (ties -> higher priority)")
    sorted_parcels = merge_sort(parcels)
    for p in sorted_parcels:
        print("  ", p)

    # ---- Phase 2b: knapsack
    banner(f"PHASE 2b: 0/1 Knapsack DP  (van capacity = {VAN_CAPACITY} kg)")
    best, chosen, dp = knapsack(sorted_parcels, VAN_CAPACITY)
    print("DP table (first 21 capacity columns):")
    print_dp_table(dp, sorted_parcels, VAN_CAPACITY, max_cols=21)
    print(f"\nMaximum total priority = {best}")
    print("Selected parcels for this trip:")
    for p in chosen:
        print("  ", p)
    print(f"Total weight loaded = {sum(p.weight for p in chosen)} / {VAN_CAPACITY} kg")

    # ---- Phase 3a: Dijkstra
    banner("PHASE 3a: Dijkstra shortest paths from depot (N0)")
    dist, prev = dijkstra(graph, 0)
    for node in sorted(dist):
        if node == 0:
            continue
        path = " -> ".join(f"N{x}" for x in get_path(prev, node))
        print(f"   N0 to N{node:<2}: {dist[node]:>3} km   path: {path}")

    # ---- Phase 3b: TSP
    banner("PHASE 3b: Nearest-Neighbour delivery route")
    stops = [p.dest for p in chosen]
    route, total, full_path = nearest_neighbor_route(graph, 0, stops)
    print("Stop order  :", " -> ".join(f"N{x}" for x in route))
    print("Road path   :", " -> ".join(f"N{x}" for x in full_path))
    print(f"Total route length = {total} km")


if __name__ == "__main__":
    main()
