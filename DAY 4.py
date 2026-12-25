## preffix sum 


def build_prefix(arr):
    prefix = []
    total = 0

    for num in arr:
        total = total + num
        prefix.append(total)

    return prefix


arr = [180907, 180908, 180909, 180910, 180911]


prefix = build_prefix(arr)

print("Original array:", arr)
print("Prefix array:", prefix)


## another sum 


def prefix_sum(arr):
    n = len(arr)
    prefix = [0] * n
    prefix[0] = arr[0]

    for i in range(1, n):
        prefix[i] = prefix[i-1] + arr[i]

    return prefix

arr = [180907, 180908, 180909, 180910, 180911]

print("Array:", arr)
print("Prefix:", prefix_sum(arr))


## finding missing number in the array using math formula and xor gate 

def find_missing_xor(arr):
    n = len(arr) + 1

    expected_xor = 0
    actual_xor = 0

    # XOR all numbers from 1 to n
    for i in range(1, n + 1):
        expected_xor ^= i

    # XOR all elements in the array
    for num in arr:
        actual_xor ^= num

    # Find the missing number
    return expected_xor ^ actual_xor


arr = [3,4,7,9,1,6,8]

print("Missing number:", find_missing_xor(arr))




def find_missing_number(arr):
    n = len(arr) + 1
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum





