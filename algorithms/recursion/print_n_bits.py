def print_n_bits(n, ones, zeros, op):
    if ones < zeros or n == 0:
        print(op)
        return

    op1 = op
    op1 += "1"
    ones += 1

    print_n_bits(n-1, ones, zeros, op1)
    if ones > zeros:
        op2 = op
        op2 += "0"
        zeros += 1
        print_n_bits(n-1, ones, zeros, op2)

def main():
    n = int(input())
    ones = 0
    zeros = 0
    op = " "
    print_n_bits(n, ones, zeros, op)

main()