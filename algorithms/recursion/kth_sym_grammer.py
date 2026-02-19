def solve(n, k):
    if n == 1 and k == 1:
        return 0
    
    mid = 2 ** (n - 1) // 2
    if k <= mid:
        return solve(n - 1, k)
    else:
        return 1 - solve(n - 1, k - mid)

def main():
    n = 4
    k = 5

    ans = solve(n, k)
    print(f"answer: {ans}")

main()