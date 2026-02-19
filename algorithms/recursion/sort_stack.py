def insert_stack(s, temp):
    if len(s) == 0 or s[len(s) - 1] <= temp:
        s.append(temp)
        return s

    val = s.pop(len(s) - 1)
    insert_stack(s, temp)
    s.append(val)
    return s

def sort_stack(s):
    stack_size = len(s)
    if stack_size <= 1:
        return s

    temp = s.pop()
    sort_stack(s)
    insert_stack(s, temp)
    return s

if __name__ == "__main__":
    s = [0, 33, 5, 2, -2, -11, 100]
    print(sort_stack(s))