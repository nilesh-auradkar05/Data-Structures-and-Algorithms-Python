# Problem: Given an array with heights of bars in a hist. Return the amount of water that can be trapped.

# Concept: Find max on the left and right of each bar
# then the water trapped is the min(max_left, max_right) - height_of_the_bar

def rain_water_trapping(arr):
    max_left = [0] * len(arr)
    max_right = [0] * len(arr)
    max_left[0] = arr[0]
    max_right[len(arr) - 1] = arr[len(arr) - 1]
    water = []
    for i in range(1, len(arr)):
        max_left[i] = max(max_left[i-1], arr[i])
        
    for i in range(len(arr) - 2, -1, -1):
        max_right[i] = max(max_right[i+1], arr[i])

    for i in range(len(arr)):
        water.append(min(max_left[i], max_right[i]) - arr[i])

    return sum(water)

arr = list(map(int, input().split(" ")))
print(rain_water_trapping(arr))