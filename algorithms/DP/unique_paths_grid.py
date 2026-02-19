def unique_paths(grid, m, n):
    if m == 1 or n == 1:
        return 1

    for i in range(1, m):
        for j in range(1, n):
            grid[i][j] = grid[i-1][j] + grid[i][j-1]

    return grid[m-1][n-1]

def main():
    m, n, = map(int, input().split())
    grid = [[1 for _ in range(n)] for _ in range(m)]
    ans = unique_paths(grid, m, n)
    print(ans)

main()