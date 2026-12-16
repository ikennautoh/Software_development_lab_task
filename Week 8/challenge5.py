# Prepare the expedition
def prepareExpedition(name, *equipment, duration=1,
                      food_cost=10, discount=0, **settings):

    # Check that the values are valid
    if duration < 0 or food_cost < 0:
        raise ValueError("Duration and food cost cannot be negative")

    if discount < 0 or discount > 100:
        raise ValueError("Discount must be between 0 and 100")

    # Calculate the food cost
    total_cost = duration * food_cost

    total_cost = total_cost - (total_cost * discount / 100)

    # Zero days means no food cost
    if duration == 0:
        total_cost = 0

    # Store the expedition information
    details = {
        "Traveller": name,
        "Equipment": equipment
    }

    details.update(settings)

    return details, total_cost, len(equipment)


# Test the function
details, cost, number_of_items = prepareExpedition(
    "Alex",
    "Sword",
    "Shield",
    "Map",
    duration=5,
    food_cost=10,
    discount=20,
    destination="Lost Kingdom",
    transport="Horse"
)

print("Expedition details:", details)
print("Food cost: £", cost)
print("Number of equipment items:", number_of_items)