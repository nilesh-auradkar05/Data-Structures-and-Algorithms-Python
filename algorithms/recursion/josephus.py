def solve(arr, n, k, ans):
    if len(arr) == 1:
        ans = arr[0]
        return ans

    index = (int(ans) + k) % len(arr)
    arr.pop(index)
    return solve(arr, n, k, index)

def main():
    n, *arr, k = map(int, input().split())
    k -= 1
    ans = solve(arr, n, k, 0)
    print(ans)

main()