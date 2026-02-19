# Problem: Given an array with stock prices for each day. Return the coutn of consecutive less than
# or equal to prices till that day.

# Concept: Find neartest greatest to left for each day.

def stock_span(arr):
    v = []
    stack = []
    for i in range(len(arr)):
        if len(stack) == 0:
            v.append(-1)
        
        elif len(stack) > 0 and arr[stack[-1]] >= arr[i]:
            v.append(stack[-1])

        elif len(stack) > 0 and arr[stack[-1]] <= arr[i]:
            while len(stack) > 0 and arr[stack[-1]] <= arr[i]:
                stack.pop()

            if len(stack) == 0:
                v.append(-1)
            else:
                v.append(stack[-1])

        stack.append(i)

    v = [i - v[i] for i in range(len(v))]

    return v

arr = list(map(int, input().split(" ")))
print(arr)
print(stock_span(arr))