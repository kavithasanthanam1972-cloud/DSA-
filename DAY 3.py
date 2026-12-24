## REVERSE OF FIRST HALF OF ARRAY


def reverse_first_half(arr):
    mid = len(arr) // 2

    left = 0
    right = mid - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]

        left += 1
        right -= 1

    return arr


arr = [3, 5, 7, 9, 11, 13]

print(reverse_first_half(arr))


## normal reverse of array



def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr

arr = [989, 234, 567, 890, 123]
print("Original:", arr)
print("Reversed:", reverse_array(arr))




## two sum problem and finding the target 


def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return True

    return False


nums = [78, 12, 34, 56, 23, 45, 67]
target = 68

print(two_sum_brute(nums, target))


## using set approach for two sum problem



def two_sum_set(nums, target):
    seen = set()

    for num in nums:
        complement = target - num

        if complement in seen:
            return True

        seen.add(num)

    return False


nums = [78, 12, 34, 56, 23, 45, 67]
target = 69

print(two_sum_set(nums, target))

