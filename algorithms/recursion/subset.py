def solve(in_str, out):
    if len(in_str) == 0:
        print("".join(out))
        return

    op1 = out.copy()
    op2 = out.copy()
    op2.append(in_str[0])
    
    rest = in_str[1:]
    solve(rest, op1)
    solve(rest, op2)
    return 

def main():
    in_str = list("aab")
    out = []
    solve(in_str, out)

main()