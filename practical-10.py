# Program 10: Kruskal's Algorithm (Minimum Spanning Tree)

parent = []

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])   # path compression
    return parent[x]

def union(a, b):
    a, b = find(a), find(b)
    if a == b:
        return False
    parent[b] = a
    return True

n, e = map(int, input("Enter number of vertices and edges: ").split())
print(f"Enter edges (u v weight), vertices numbered 0 to {n - 1}:")
edges = []
for _ in range(e):
    u, v, w = map(int, input().split())
    edges.append((w, u, v))

edges.sort()
parent = list(range(n))

total, count = 0, 0
print("\nEdges in the Minimum Spanning Tree:")
for w, u, v in edges:
    if count == n - 1:
        break
    if union(u, v):
        print(f"{u} - {v}  (weight {w})")
        total += w
        count += 1

if count != n - 1:
    print("Graph is not connected; no spanning tree exists.")
else:
    print("Total cost of MST =", total)
