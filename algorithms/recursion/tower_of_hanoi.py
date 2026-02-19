def solve(n, s, d, h):
    if n == 1:
        print(f"moving disk {n} from {s} to {d}")
        return

    solve(n-1, s, h, d)
    print(f"moved disk {n} from {s} to {d}")
    solve(n-1, h, d, s)
    return

def main():
    n = 3
    s, h, d = 1, 2, 3
    solve(n, s, d, h)

main()