"""benchmark.py - Phase 4: runtime testing on small and large inputs + runtime chart."""
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from parcel import generate_parcels, generate_graph
from sorting import merge_sort
from knapsack import knapsack
from graph import dijkstra
from tsp import nearest_neighbor_route

SIZES = [10, 50, 100, 200, 400, 800]
CAPACITY = 200


def timed(fn, *args):
    t = time.perf_counter()
    out = fn(*args)
    return out, (time.perf_counter() - t) * 1000      # milliseconds


def run():
    rows = []
    for n in SIZES:
        nodes = max(20, n)                       # graph grows with parcels
        parcels = generate_parcels(n, nodes)
        graph = generate_graph(nodes)

        sorted_p, t_sort = timed(merge_sort, parcels)
        (best, chosen, _), t_knap = timed(knapsack, sorted_p, CAPACITY)
        _, t_dij = timed(dijkstra, graph, 0)
        stops = [p.dest for p in chosen]
        (_, km, _), t_tsp = timed(nearest_neighbor_route, graph, 0, stops)

        # correctness checks
        assert all(_k(a) <= _k(b) for a, b in zip(sorted_p, sorted_p[1:])), "sort failed"
        assert sum(p.weight for p in chosen) <= CAPACITY, "knapsack overweight"
        rows.append((n, nodes, t_sort, t_knap, t_dij, t_tsp, best, km))
    return rows


def _k(p):
    return (p.deadline, -p.priority)


def report(rows):
    print(f"{'Parcels':>8}{'Nodes':>7}{'Sort ms':>10}{'Knap ms':>10}{'Dijk ms':>10}"
          f"{'TSP ms':>10}{'Value':>7}{'Route km':>10}")
    print("-" * 72)
    for n, nodes, a, b, c, d, v, km in rows:
        print(f"{n:>8}{nodes:>7}{a:>10.3f}{b:>10.3f}{c:>10.3f}{d:>10.3f}{v:>7}{km:>10}")
    print("\nAll correctness checks passed (sorted order valid, load <= capacity).")


def plot(rows, path="runtime_chart.png"):
    ns = [r[0] for r in rows]
    plt.figure(figsize=(9, 5.5))
    for idx, name, style in [(2, "Merge sort", "o-"), (3, "Knapsack DP", "s-"),
                             (4, "Dijkstra", "^-"), (5, "Nearest-neighbour TSP", "d-")]:
        plt.plot(ns, [r[idx] for r in rows], style, label=name, linewidth=2)
    plt.xlabel("Number of parcels (n)")
    plt.ylabel("Runtime (ms)")
    plt.title("Courier Planning - Runtime of Major Steps vs Input Size")
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(path, dpi=150)


if __name__ == "__main__":
    data = run()
    report(data)
    plot(data)
    print("Chart saved: runtime_chart.png")
