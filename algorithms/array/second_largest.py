import sys

# 2 pointer method
def second_largest(arr, largest, second_largest_val):
    for i in range(0, len(arr)):
        if arr[i] > largest:
            second_largest_val = largest
            largest = arr[i]

        elif arr[i] > second_largest_val and arr[i] < largest or arr[i] != largest:
            second_largest_val = arr[i]

    print(f"Second largest value is: {second_largest_val}")

def second_smallest(arr, smallest, second_smallest_val):
    for i in range(0, len(arr)):
        if arr[i] < smallest:
            second_smallest_val = smallest
            smallest = arr[i]

        elif arr[i] < second_smallest_val and arr[i] > smallest or arr[i] == smallest:
            second_smallest_val = arr[i]

    print(f"Second smallest value is: {second_smallest_val}")


if __name__ == "__main__":
    arr = [4, 2, 6, 4, 7, 9, 11]
    largest = arr[0]
    second_largest_val = -sys.maxsize - 1
    second_largest(arr, largest, second_largest_val)

    smallest = arr[0]
    second_smallest_val = sys.maxsize
    second_smallest(arr, smallest, second_smallest_val)