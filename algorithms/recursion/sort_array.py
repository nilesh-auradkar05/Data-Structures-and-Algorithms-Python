def insert_arr(new_arr, temp):
    if len(new_arr) == 0 or new_arr[len(new_arr) - 1] <= temp:
        new_arr.append(temp)
        return

    val = new_arr.pop(len(new_arr) - 1)
    insert_arr(new_arr, temp)
    new_arr.append(val)
    return new_arr

def sort_arr(arr):
    arr_size = len(arr)
    if arr_size <= 1:
        print(f"Base case Matched arr_size: {arr_size} <= 1, returning arr: {arr}")
        return arr

    temp = arr.pop(arr_size - 1)
    print(f"temp: {temp}")
    print(f"before sort_arr: {arr}")
    sort_arr(arr)
    print(f"after sort_arr: {arr}")
    print(f"before insert_arr: {arr}")
    insert_arr(arr, temp)
    print(f"after insert_arr: {arr}")
    print(f"returning arr: {arr}")
    return arr

if __name__ == "__main__":
    arr = [5, 1, 4, 2, 3]
    print(sort_arr(arr))