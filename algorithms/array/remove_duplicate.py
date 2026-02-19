def remove_duplicate_set(arr):
    new_arr = set()
    for i in arr:
        if i not in new_arr:
            new_arr.add(i)
        continue

    print(new_arr)

def remove_duplicate_two_pointer(arr):
    i = 0
    for j in range(1, len(arr)):
        if arr[i] != arr[j]:
            arr[i+1] = arr[j]
            i += 1

    print(arr[:i+1])

if __name__ == "__main__":
    arr = [1,2,2,3,4,4,4,5,5]
    remove_duplicate_set(arr)
    remove_duplicate_two_pointer(arr)
    