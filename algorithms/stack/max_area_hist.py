# Problem: Given an array with heights of bars in a hist.
# Return the maximum area of the hist.

# Concept: Find next smallest to left and right.

# import sys
# from pathlib import Path
# sys.path.insert(0, str(Path(__file__).parent))

def next_smallest_to_left(arr):
    v = []
    stack = []
    for i in range(len(arr)):
        if len(stack) == 0:
            v.append(-1)

        elif len(stack) > 0 and arr[stack[-1]] < arr[i]:
            v.append(stack[-1])
        elif len(stack) > 0 and arr[stack[-1]] >= arr[i]:
            while len(stack) > 0 and arr[stack[-1]] >= arr[i]:
                stack.pop()
            if len(stack) == 0:
                v.append(-1)
            else:
                v.append(stack[-1])

        stack.append(i)

    return v

def next_smallest_to_right(arr):
    v = []
    stack = []
    for i in range(len(arr)-1, -1, -1):
        if len(stack) == 0:
            v.append(len(arr))
        elif len(stack) > 0 and arr[stack[-1]] < arr[i]:
            v.append(stack[-1])
        elif len(stack) > 0 and arr[stack[-1]] >= arr[i]:
            while len(stack) > 0 and arr[stack[-1]] >= arr[i]:
                stack.pop()
            if len(stack) == 0:
                v.append(len(arr))
            else:
                v.append(stack[-1])

        stack.append(i)

    return v[::-1]

def max_area_hist(arr):
    nsl = next_smallest_to_left(arr)
    nsr = next_smallest_to_right(arr)
    print(f"nsr: {nsr}")
    print(f"nsl: {nsl}")
    width = [nsr[i] - nsl[i] - 1 for i in range(len(arr))]
    print(f"width: {width}")
    area = [arr[i] * width[i] for i in range(len(arr))]
    print(f"area: {area}")
    print(f"max area hist: {max(area)}")
    # return max(area)

arr = list(map(int, input().split(" ")))
print(f"initial arr: {arr}")
max_area_hist(arr)