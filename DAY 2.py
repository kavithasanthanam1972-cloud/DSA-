## arrays examples 


def find_largest_and_second_largest(arr):
    largest = float('-inf')
    second_largest = float('-inf')

    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num

        elif num > second_largest and num != largest:
            second_largest = num

    return largest, second_largest


numbers = [10, 25, 5, 40, 30]

result = find_largest_and_second_largest(numbers)

print("Largest number:", result[0])
print("Second largest number:", result[1])



## example 2 


arr = [10, 15, 20, 25, 30, 35, 40]

for num in arr:
    if num % 2 == 0:
        print(num)