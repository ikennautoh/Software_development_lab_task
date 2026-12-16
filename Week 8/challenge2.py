# Calculate the total value of the treasure
def calculateTreasure(*values, fee=0, multiplier=1):

    total = sum(values)

    total = total * multiplier

    total = total - fee

    return total


# Test the function
print(calculateTreasure(10, 20, 30))
print(calculateTreasure(5, -2, 8, 4))
print(calculateTreasure())
print(calculateTreasure(10, 20, 30, fee=5))
print(calculateTreasure(10, 20, multiplier=2))
print(calculateTreasure(10, 20, fee=5, multiplier=2))