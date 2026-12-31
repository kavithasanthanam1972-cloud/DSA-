## two sum II - Input array is sorted

def twoSum(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left < right:
        total = numbers[left] + numbers[right]

        if total == target:
            return [left + 1, right + 1]

        elif total < target:
            left += 1

        else:
            right -= 1


# main code

numbers = [588, 180907, 180908, 180909, 180910, 180911]
target = 180911

result = twoSum(numbers, target)

print("Numbers:", numbers)
print("Target:", target)
print("Indices:", result)


#three sum solution 



def threeSum(nums):
    nums.sort()
    result = []

    for i in range(len(nums)):

        # Skip duplicate elements
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left = i + 1
        right = len(nums) - 1

        while left < right:

            total = nums[i] + nums[left] + nums[right]

            if total < 0:
                left += 1

            elif total > 0:
                right -= 1

            else:
                result.append([nums[i], nums[left], nums[right]])

                left += 1
                right -= 1

                # Skip duplicate left values
                while left < right and nums[left] == nums[left - 1]:
                    left += 1

                # Skip duplicate right values
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

    return result


# Test cases
nums = [-1, 0, 1, 2, -1, -4]

print("Input:", nums)
print("Output:", threeSum(nums))



