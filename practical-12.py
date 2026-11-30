# Program 12: Travelling Salesman Problem (Dynamic Programming with bitmask)

n = int(input("Enter number of cities: "))
print("Enter cost matrix row by row:")
cost = [list(map(int, input().split())) for _ in range(n)]

INF = float("inf")
full = 1 << n
# dp[mask][i] = min cost to visit cities in mask, starting at 0 and ending at i
dp = [[INF] * n for _ in range(full)]
par = [[-1] * n for _ in range(full)]
dp[1][0] = 0

for mask in range(1, full):
    if not mask & 1:
        continue
    for i in range(n):
        if not mask & (1 << i) or dp[mask][i] == INF:
            continue
        for j in range(n):
            if mask & (1 << j):
                continue
            nm = mask | (1 << j)
            if dp[mask][i] + cost[i][j] < dp[nm][j]:
                dp[nm][j] = dp[mask][i] + cost[i][j]
                par[nm][j] = i

best, last = INF, -1
for i in range(1, n):
    if dp[full - 1][i] + cost[i][0] < best:
        best = dp[full - 1][i] + cost[i][0]
        last = i

path, mask, cur = [], full - 1, last
while cur != -1:
    path.append(cur)
    p = par[mask][cur]
    mask ^= (1 << cur)
    cur = p

print("\nMinimum tour cost =", best)
print("Path:", " -> ".join(map(str, path[::-1] + [0])))
