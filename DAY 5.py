## removing duplicates from a list or array 



def remove_duplicates(arr):
    if not arr:
        return 0

    i = 0   # pointer for unique elements

    for j in range(1, len(arr)):
        if arr[j] != arr[i]:
            i += 1
            arr[i] = arr[j]

    return i + 1   # new length of array with unique elements


arr = [1, 1, 2, 2, 3, 4, 4, 5]
new_length = remove_duplicates(arr)

print("New length:", new_length)
print("Array after removing duplicates:", arr[:new_length])




## example question


def remove_duplicates(arr):
    seen = set()
    result = []

    for value in arr:
        if value not in seen:
            seen.add(value)
            result.append(value)

    return result


arr = [10, 3, 7, 3, 10, 5, 7]

print(remove_duplicates(arr))