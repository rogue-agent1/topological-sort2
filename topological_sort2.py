#!/usr/bin/env python3
"""topological_sort2 - Topological sort with cycle detection (Kahn's algorithm)."""
import argparse, json
from collections import deque, defaultdict

def topo_sort(graph: dict) -> tuple:
    in_degree = defaultdict(int)
    all_nodes = set(graph.keys())
    for u in graph:
        for v in graph[u]:
            in_degree[v] += 1; all_nodes.add(v)
    queue = deque(v for v in all_nodes if in_degree[v] == 0)
    result = []
    while queue:
        u = queue.popleft(); result.append(u)
        for v in graph.get(u, []):
            in_degree[v] -= 1
            if in_degree[v] == 0: queue.append(v)
    has_cycle = len(result) != len(all_nodes)
    return result, has_cycle

def main():
    p = argparse.ArgumentParser(description="Topological sort")
    p.add_argument("file", help="JSON adjacency list")
    args = p.parse_args()
    graph = json.loads(open(args.file).read())
    order, has_cycle = topo_sort(graph)
    if has_cycle: print("WARNING: Graph has a cycle!")
    print(f"Order: {' -> '.join(map(str, order))}")

if __name__ == "__main__":
    main()
