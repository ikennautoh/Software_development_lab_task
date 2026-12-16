# Count the digits in a number using recursion
def countDigits(number):

    number = abs(int(number))

    # Stop when the number has one digit
    if number < 10:
        return 1

    return 1 + countDigits(number // 10)


# Process the treasures
def treasureVault(*treasures, minimum=0, tax=0,
                  multiplier=1, ascending=True, condition=None):

    # Check that the settings are valid
    if tax < 0 or tax > 100:
        raise ValueError("Tax must be between 0 and 100")

    if multiplier < 0:
        raise ValueError("Multiplier cannot be negative")

    processed = []

    # Check each treasure
    for value in treasures:

        if value < minimum:
            continue

        if condition is not None and not condition(value):
            continue

        # Apply the multiplier and tax
        new_value = value * multiplier

        new_value = new_value - (new_value * tax / 100)

        processed.append(new_value)

    # Sort the treasures
    processed = sorted(processed, reverse=not ascending)

    # Calculate the results
    total = sum(processed)
    count = len(processed)

    if count == 0:
        average = 0
        highest = None
        digits = 0

    else:
        average = total / count
        highest = max(processed)

        # Count all the digits
        digits = sum(countDigits(value) for value in processed)

    return processed, total, count, average, highest, digits


# Test 1: All treasures qualify
result = treasureVault(10, 20, 30)

print("Test 1:", result)


# Test 2: Only some treasures qualify
result = treasureVault(
    10, 20, 30, 40,
    minimum=20,
    tax=10,
    multiplier=2
)

print("Test 2:", result)


# Test 3: No treasures qualify
result = treasureVault(
    10, 20, 30,
    minimum=100
)

print("Test 3:", result)