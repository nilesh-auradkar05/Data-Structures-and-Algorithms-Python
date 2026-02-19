def solve(in_str, out):
    if len(in_str) == 0:
        print("".join(out))
        return

    if in_str[0].isalpha():
        op1 = out.copy()
        op2 = out.copy()
        op1.append(in_str[0].lower())
        op2.append(in_str[0].upper())
        rest = in_str[1:]
        solve(rest, op1)
        solve(rest, op2)
    elif in_str[0].isdigit():
        op1 = out.copy()
        op1.append(in_str[0])
        rest = in_str[1:]
        solve(rest, op1)

def main():
    in_str = list("a1BC")
    out = []
    solve(in_str, out)

main()