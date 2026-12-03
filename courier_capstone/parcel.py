"""parcel.py - Data model and dataset generators for the Courier Planning System."""
import random
from dataclasses import dataclass


@dataclass
class Parcel:
    """A single parcel to be delivered."""
    pid: int          # unique parcel id
    weight: int       # weight in kg
    priority: int     # 1 (low) .. 10 (urgent) -> used as knapsack value
    deadline: int     # delivery deadline in hours from now
    dest: int         # destination node id in the customer graph

    def __repr__(self):
        return (f"P{self.pid:<3} w={self.weight:<3}kg pri={self.priority:<2} "
                f"deadline={self.deadline:<3}h dest=N{self.dest}")


def generate_parcels(n, num_nodes, seed=42):
    """Create n random parcels. Destinations are customer nodes 1..num_nodes-1
    (node 0 is the depot)."""
    rng = random.Random(seed)
    return [Parcel(pid=i + 1,
                   weight=rng.randint(1, 20),
                   priority=rng.randint(1, 10),
                   deadline=rng.randint(1, 72),
                   dest=rng.randint(1, num_nodes - 1))
            for i in range(n)]


def generate_graph(num_nodes, seed=7, extra_edge_factor=3):
    """Build a connected, weighted, undirected road network as an adjacency list.
    Node 0 = depot. Edge weight = distance in km.
    Returns {node: [(neighbour, distance), ...]}"""
    rng = random.Random(seed)
    graph = {i: [] for i in range(num_nodes)}

    def add(u, v, w):
        graph[u].append((v, w))
        graph[v].append((u, w))

    # spanning chain guarantees connectivity
    order = list(range(num_nodes))
    rng.shuffle(order)
    for a, b in zip(order, order[1:]):
        add(a, b, rng.randint(2, 20))
    # extra random roads
    seen = {(min(u, v), max(u, v)) for u in graph for v, _ in graph[u]}
    for _ in range(num_nodes * extra_edge_factor):
        u, v = rng.randrange(num_nodes), rng.randrange(num_nodes)
        key = (min(u, v), max(u, v))
        if u != v and key not in seen:
            seen.add(key)
            add(u, v, rng.randint(2, 25))
    return graph
