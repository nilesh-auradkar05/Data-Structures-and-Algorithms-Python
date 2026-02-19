def naive_climbStairs(n):
    if n == 0:
        return 1
    
    if n == 1:
        return 1

    if n == 2:
        return 2

    return naive_climbStairs(n-1) + naive_climbStairs(n-2)

def dp_climbStairs(n: int, dp: dict[int, int]) -> int:
    if n == 0:
        return 1

    if n in dp:
        return dp[n]

    if n == 1:
        return 1

    if n == 2:
        return 2

    dp[n] = dp_climbStairs(n-1, dp) + dp_climbStairs(n-2, dp)
    return dp[n]

def main():
    n = int(input())
    result = naive_climbStairs(n)
    print(result)
    dp_result = dp_climbStairs(n, dp={})
    print(dp_result)

main()