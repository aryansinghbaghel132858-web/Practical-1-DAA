# Program 11: Floyd-Warshall Algorithm (All-Pairs Shortest Path)

INF = 999

n = int(input("Enter number of vertices: "))
print(f"Enter cost matrix row by row (use {INF} for no edge, 0 on diagonal):")
d = [list(map(int, input().split())) for _ in range(n)]

for k in range(n):
    for i in range(n):
        for j in range(n):
            if d[i][k] + d[k][j] < d[i][j]:
                d[i][j] = d[i][k] + d[k][j]

print("\nAll-pairs shortest path matrix:")
for row in d:
    print("".join(f"{x:5}" for x in row))
