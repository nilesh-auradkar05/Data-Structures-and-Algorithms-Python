def solve(s, k):
    if k == 1:
        ele = s.pop()
        print(f"popped element: {ele}")
        return

    temp = s.pop()
    solve(s, k - 1)
    s.append(temp)
    return s

def main():
    s = [1, 2, 33, 4, 5]
    k = (len(s) // 2) + 1
    s_return = solve(s, k)
    print(f"final stack: {s_return}")


main()