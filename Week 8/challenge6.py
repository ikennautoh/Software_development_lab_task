# Calculate a number raised to a power using recursion
def calculatePower(base, exponent):

    # Check that the exponent is valid
    if not isinstance(exponent, int) or isinstance(exponent, bool):
        raise ValueError("Exponent must be an integer")

    if exponent < 0:
        raise ValueError("Exponent cannot be negative")

    # Stop when the exponent reaches zero
    if exponent == 0:
        return 1

    # Call the function again with a smaller exponent
    return base * calculatePower(base, exponent - 1)


# Calculate the total using recursion
def recursiveTreasureSum(values, multiplier=1):

    # Stop when the list is empty
    if len(values) == 0:
        return 0

    # Add the first value to the remaining values
    total = values[0] + recursiveTreasureSum(values[1:])

    return total * multiplier if len(values) == 1 else total


# Test the functions
print("Power:", calculatePower(2, 3))

numbers = [10, 20, 30, -5]

print("Treasure total:", recursiveTreasureSum(numbers))
print("Total with multiplier:", recursiveTreasureSum(numbers, 2))