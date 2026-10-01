# Brute Solution
prices = [7, 1, 5, 3, 6, 4]


def maxProfit(prices):
    n = len(prices)
    profit = 0
    for i in range(n - 1):
        for j in range(i + 1, n):
            result = prices[j] - prices[i]

            profit = max(profit, result)

    if profit > 0:
        return profit
    return


# Optimal Solution (DP) DP -> using the previous information or remmembering the previouss info.
prices = [7, 6, 5, 4, 100, 1, 101]


def maxProfit_optimal(prices):
    min_value = prices[0]
    profit = 0
    for price in prices:
        profit = max(profit, price - min_value)
        min_value = min(min_value, price)

    return profit


print(maxProfit_optimal(prices))
