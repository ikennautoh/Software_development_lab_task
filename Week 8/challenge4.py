# List of treasures
treasures = [
    ("Ruby", 120, 3),
    ("Emerald", 80, 5),
    ("Diamond", 300, 1),
    ("Sapphire", 150, 2),
    ("Pearl", 60, 8)
]

# Sort treasures alphabetically
alphabetical = sorted(treasures, key=lambda x: x[0])

print("Alphabetical order:")
print(alphabetical)


# Sort by individual value, highest first
by_value = sorted(treasures, key=lambda x: x[1], reverse=True)

print("Highest individual value:")
print(by_value)


# Only keep treasures worth more than 100
expensive = list(filter(lambda x: x[1] > 100, treasures))

print("Treasures worth more than 100:")
print(expensive)


# Calculate each treasure's total value
total_values = list(map(lambda x: (x[0], x[1] * x[2]), treasures))

print("Total value of each treasure:")
print(total_values)


# Sort by total value, highest first
by_total = sorted(
    treasures,
    key=lambda x: (x[1] * x[2], x[0]),
    reverse=True
)

print("Sorted by total value:")
print(by_total)