# Generate crystal values one at a time
def crystalSequence(count, start=1, step=2, condition=None):

    # Check that the inputs are valid
    if count < 0:
        raise ValueError("Count cannot be negative")

    if step == 0:
        raise ValueError("Step cannot be zero")

    number = start
    produced = 0

    # Keep generating values until enough are produced
    while produced < count:

        # Check if the value meets the condition
        if condition is None or condition(number):

            yield number

            produced += 1

        number += step


# Test the function
for crystal in crystalSequence(5):
    print(crystal)


print("Only even numbers:")

for crystal in crystalSequence(5, condition=lambda x: x % 2 == 0):
    print(crystal)