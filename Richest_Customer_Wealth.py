#Richest Customer Wealth

def maximumWealth(accounts):
    max_wealth = 0

    for customer in accounts:
        wealth = sum(customer)
        if wealth > max_wealth:
            max_wealth = wealth

    return max_wealth


accounts = [
    [1, 2, 3],
    [3, 2, 1]
]

print(maximumWealth(accounts))


print(len(accounts[0])) # array and string list,dictionary, tuple, set





