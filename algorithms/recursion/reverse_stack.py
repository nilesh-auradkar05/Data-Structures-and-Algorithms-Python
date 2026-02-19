def insert(s, ele):
    if len(s) == 0:
        s.append(ele)
        return

    temp = s.pop()                  # 4
    insert(s, ele)                  # [1, 2, 3] , 5
    s.append(temp)                  # [1, 2, 3, 5, 4]
    return s

def reverse_stack(s):
    if len(s) == 1:
        return

    temp = s.pop()                  # 5
    reverse_stack(s)                # [1, 2, 3, 4]
    insert(s, temp)                 # [1, 2, 3, 4] , 5
    return s

def main():
    s = [1, 2, 3, 4, 5]
    rev_s = reverse_stack(s)
    print(f"reverse_stack: {rev_s}")

main()