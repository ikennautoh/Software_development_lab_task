# Analyse the value of the coins
def analyseGold(*coins, multiplier=1):

    coins = [coin * multiplier for coin in coins]

    if len(coins) == 0:
        return 0, 0, None, None, 0

    total = sum(coins)
    count = len(coins)
    highest = max(coins)
    lowest = min(coins)
    average = total / count

    return total, count, highest, lowest, average


# Test the function
total, count, highest, lowest, average = analyseGold(10, 20, 30)

print("Total:", total)
print("Number of coins:", count)
print("Highest value:", highest)
print("Lowest value:", lowest)
print("Average:", average)