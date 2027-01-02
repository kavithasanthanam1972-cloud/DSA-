## max subarray sum

def maxSubArray(nums):
    current_sum = nums[0]
    max_sum = nums[0]

    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)

    return max_sum

nums = list(map(int, input("Enter array elements: ").split()))

result = maxSubArray(nums)

print("Maximum Subarray Sum:", result)


##Best Time to Buy and Sell Stock.



def maxProfit(prices):
    min_price = prices[0]
    max_profit = 0

    for price in prices:
        if price < min_price:
            min_price = price

        profit = price - min_price

        if profit > max_profit:
            max_profit = profit

    return max_profit

prices = list(map(int, input("Enter stock prices: ").split()))

result = maxProfit(prices)

print("Maximum Profit:", result)

