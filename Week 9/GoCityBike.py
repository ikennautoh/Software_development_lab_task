
# CityBikeGo Data Analytics Activity
# Using Sets, Tuples and Dictionaries

# -----------------------------------------
# 1. CUSTOMER BOOKING DATA
# -----------------------------------------

# Customer bookings from two different months
customerListMonthOne = [
    "Ali", "Ben", "Ali", "Dana", "Cara", "Ben"
]

customerListMonthTwo = [
    "Ali", "Ella", "Ben", "Frank", "Cara", "Ben"
]

# Convert lists into sets to remove duplicate names
customersMonthOne = set(customerListMonthOne)
customersMonthTwo = set(customerListMonthTwo)


# -----------------------------------------
# 2. CUSTOMER ANALYSIS USING SETS
# -----------------------------------------

# Union: Find all unique customers across both months
allCustomers = customersMonthOne.union(customersMonthTwo)

# Intersection: Find customers who used the service in both months
regularCustomers = customersMonthOne.intersection(customersMonthTwo)

# Difference: Find customers who are new this month
newCustomers = customersMonthTwo.difference(customersMonthOne)

# Difference: Find customers who did not return this month
inactiveCustomers = customersMonthOne.difference(customersMonthTwo)

# Set operators can also be used
print("Set Union:", customersMonthOne | customersMonthTwo)
print("Set Intersection:", customersMonthOne & customersMonthTwo)
print("Set Difference:", customersMonthTwo - customersMonthOne)

# Check other set methods
print("Are regular customers a subset?",
      regularCustomers.issubset(allCustomers))

print("Are all customers a superset?",
      allCustomers.issuperset(regularCustomers))

print("Are the new and inactive customers separate?",
      newCustomers.isdisjoint(inactiveCustomers))

# Copy a set
customerCopy = allCustomers.copy()


# -----------------------------------------
# 3. BOOKING DATA USING TUPLES
# -----------------------------------------

# Each booking contains:
# (Customer ID, Station Name, Day Type, Duration Hours)

bookingData = [
    ("Ali", "StationA", "Weekday", 2),
    ("Ben", "StationB", "Weekend", 1),
    ("Ali", "StationA", "Weekday", 3),
    ("Cara", "StationC", "Weekday", 2),
    ("Ella", "StationB", "Weekend", 2)
]

# Access information using tuple indexing
print("\nFirst booking:", bookingData[0])
print("First customer:", bookingData[0][0])
print("Booking duration:", bookingData[0][3])

# Unpack a booking into separate variables
customer, station, dayType, duration = bookingData[0]

print("Customer:", customer)
print("Station:", station)
print("Day:", dayType)
print("Duration:", duration)

# Combine two tuples
tupleA = (1, 2, 3)
tupleB = (4, 5, 6)

combinedTuples = tupleA + tupleB
print("Combined tuples:", combinedTuples)

# Repeat a tuple
repeatedTuple = tupleA * 2
print("Repeated tuple:", repeatedTuple)

# Check if a value exists in a tuple
print("Is 2 in tupleA?", 2 in tupleA)

# Tuple methods
numbers = (1, 2, 2, 3, 4)

print("Number of 2s:", numbers.count(2))
print("Position of 3:", numbers.index(3))


# -----------------------------------------
# 4. STATION ANALYSIS USING DICTIONARIES
# -----------------------------------------

# Store the number of bookings at each station
stationBookings = {}

# Store the number of different customers at each station
stationCustomers = {}

# Go through every booking
for booking in bookingData:

    customer, station, dayType, duration = booking

    # Count bookings at each station
    stationBookings[station] = stationBookings.get(station, 0) + 1

    # Add customers to each station
    stationCustomers.setdefault(station, set())
    stationCustomers[station].add(customer)


# -----------------------------------------
# 5. CUSTOMER HOURS USING DICTIONARIES
# -----------------------------------------

# Store the total cycling hours for each customer
customerHours = {}

for booking in bookingData:

    customer, station, dayType, duration = booking

    # Add the cycling hours to the customer's total
    customerHours[customer] = customerHours.get(customer, 0) + duration


# -----------------------------------------
# 6. LOYALTY CUSTOMERS
# -----------------------------------------

# Customers who qualify for loyalty discounts
loyalCustomers = {"Ali", "Cara"}

# Find customers who qualify for discounts
discountCustomers = regularCustomers.intersection(loyalCustomers)


# -----------------------------------------
# 7. DICTIONARY METHODS
# -----------------------------------------

# Get: Safely access a value
print("\nAli's cycling hours:", customerHours.get("Ali", 0))

# Setdefault: Add a customer if they do not exist
customerHours.setdefault("Frank", 0)

# Update: Add or change dictionary values
customerHours.update({"Frank": 2})

# Copy: Make a copy of the dictionary
customerHoursCopy = customerHours.copy()

# Keys: Display all customer names
print("Customer names:", list(customerHours.keys()))

# Values: Display all cycling hours
print("Cycling hours:", list(customerHours.values()))

# Items: Display customer names and hours together
print("Customer details:", list(customerHours.items()))

# Fromkeys: Create a new dictionary with default values
stationNames = ["StationA", "StationB", "StationC"]

emptyStationData = dict.fromkeys(stationNames, 0)
print("New station dictionary:", emptyStationData)

# Pop: Remove a specific customer from a COPY
temporaryData = customerHours.copy()
removedValue = temporaryData.pop("Frank", 0)
print("Removed customer hours:", removedValue)

# Popitem: Remove the last item from a COPY
removedItem = temporaryData.popitem()
print("Last item removed:", removedItem)

# Clear: Empty a temporary dictionary
temporaryData.clear()
print("Cleared dictionary:", temporaryData)


# -----------------------------------------
# 8. DATA CONVERSIONS
# -----------------------------------------

# List to set: Remove duplicate customers
customerSet = set(customerListMonthOne)
print("\nList to set:", customerSet)

# Set to list
customerList = list(customerSet)
print("Set to list:", customerList)

# Set to tuple
customerTuple = tuple(customerSet)
print("Set to tuple:", customerTuple)

# Set of tuples to dictionary
stationPairs = {
    ("StationA", 2),
    ("StationB", 2),
    ("StationC", 1)
}

stationDictionary = dict(stationPairs)
print("Set of tuples to dictionary:", stationDictionary)

# Dictionary keys, values and items to lists
customerKeys = list(customerHours.keys())
customerValues = list(customerHours.values())
customerItems = list(customerHours.items())

print("Dictionary keys:", customerKeys)
print("Dictionary values:", customerValues)
print("Dictionary items:", customerItems)

# Dictionary keys to a set
customerKeySet = set(customerHours.keys())
print("Dictionary keys to set:", customerKeySet)


# -----------------------------------------
# 9. FIND THE BUSIEST STATION
# -----------------------------------------

# Find the station with the highest number of bookings
busiestStation = max(stationBookings, key=stationBookings.get)

mostBookings = stationBookings[busiestStation]


# -----------------------------------------
# 10. FINAL COMPANY SUMMARY REPORT
# -----------------------------------------

print("\n====================================")
print("       CITYBIKEGO SUMMARY REPORT")
print("====================================")

print("\nCUSTOMER ANALYSIS")

print("Total unique customers:", len(allCustomers))

print("Regular customers:", regularCustomers)

print("New customers:", newCustomers)

print("Inactive customers:", inactiveCustomers)

print("Loyalty discount customers:", discountCustomers)


print("\nSTATION ACTIVITY")

for station in stationBookings:

    print(station,
          "- Bookings:", stationBookings[station],
          "- Different customers:", len(stationCustomers[station]))


print("\nCUSTOMER CYCLING HOURS")

for customer in customerHours:

    print(customer, "-", customerHours[customer], "hours")


print("\nBUSIEST STATION")

print(busiestStation, "with", mostBookings, "bookings")


print("\n====================================")
print("       END OF SUMMARY REPORT")
print("====================================")
