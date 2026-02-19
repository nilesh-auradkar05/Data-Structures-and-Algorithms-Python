def next_smallest_to_right(arr):
    v = []
    stack = []
    for i in range(len(arr)-1, -1, -1):
        if len(stack) == 0:
            v.append(-1)
        elif len(stack) > 0 and stack[-1] < arr[i]:
            v.append(stack[-1])
        elif len(stack) > 0 and stack[-1] >= arr[i]:
            while len(stack) > 0 and stack[-1] >= arr[i]:
                stack.pop()

            if len(stack) == 0:
                v.append(-1)
            else:
                v.append(stack[-1])

        stack.append(arr[i])
    
    return v[::-1]

arr = list(map(int, input().split(" ")))
print(arr)
print(next_smallest_to_right(arr))