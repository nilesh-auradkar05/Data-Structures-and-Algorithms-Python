def solve(o, c, out, vec):
    if o == 0 and c == 0:
        vec.append(out)
        return vec

    if o != 0:
        op1 = out.copy()
        op1.append("(")
        solve(o - 1, c, op1, vec)

    if c > o:
        op2 = out.copy()
        op2.append(")")
        solve(o, c - 1, op2, vec)
    
    return vec

def main():
    n = 3
    o = c = n
    out = []
    vec = []
    return_vec = solve(o, c, out, vec)
    print(["".join(arr) for arr in return_vec])

main()