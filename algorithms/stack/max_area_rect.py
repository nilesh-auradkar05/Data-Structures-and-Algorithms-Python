# Problem: Given a 2D matrix with 0s and 1s. Return the maximum area of the rectangle formed by 1s.
# Concept: Treat each row as a hist with values as the height of the bars
# calculate area of the hist for each row and return the max area of all the hists together.

def max_area_hist(arr):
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

    print(f"arr: {arr}")
    nsr = next_smallest_to_right(arr)
    print(f"nsr: {nsr}")
    nsl = next_smallest_to_left(arr)
    print(f"nsl: {nsl}")
    width = [nsr[i] - nsl[i] - 1 for i in range(len(arr))]
    print(f"width: {width}")
    area = [arr[i] * width[i] for i in range(len(arr))]
    print(f"area: {area}")
    print(f"max area from hist: {max(area)}")
    return max(area)

def max_area_rect(mat):
    v = []
    for j in range(len(mat[0])):
        v.append(mat[0][j])

    max_area = max_area_hist(v)
    for i in range(1, len(mat)):
        for j in range(len(mat[i])):
            if mat[i][j] == 0:
                v[j] = 0
            else:
                v[j] = v[j] + mat[i][j]
            
        max_area = max(max_area, max_area_hist(v))

    return max_area

mat = [
    [0, 1, 1, 0],
    [1, 1, 1, 1],
    [1, 1, 1, 1],
    [1, 1, 0, 0],
]
print(max_area_rect(mat))