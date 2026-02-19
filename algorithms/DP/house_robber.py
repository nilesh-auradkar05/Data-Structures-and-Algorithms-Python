def house_robber(n, arr):
    if n == 0:
        return 0

    prev2 = arr[0]
    prev1 = max(arr[0], arr[1])

    for i in range(2, n):
        curr_cost = max(prev1, prev2 + arr[i])
        prev2 = prev1
        prev1 = curr_cost
    
    return max(prev1, prev2)

def main():
    n, *arr = map(int, input().split())
    print(house_robber(n, arr))

main()