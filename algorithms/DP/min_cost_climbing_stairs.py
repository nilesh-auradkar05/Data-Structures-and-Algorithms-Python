def min_cost_climbing_stairs(cost, n):
    if n == 0:
        return 0
    prev2 = cost[0]
    prev1 = min(cost[0], cost[1])

    for i in range(2, n):
        curr_cost = min(prev1, prev2) + cost[i]
        prev2 = prev1
        prev1 = curr_cost

    return min(prev1, prev2)
    
def main():
    n, *cost = map(int, input().split())
    print(min_cost_climbing_stairs(cost, n))

main()