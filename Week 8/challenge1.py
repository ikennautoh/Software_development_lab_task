# Create a password using the traveller's details
def createPassword(name, number=100, kingdom="PYTHON"):

    name = name.upper()

    password = kingdom + "-" + name + "-" + str(number)

    return password


# Test the function
print(createPassword("Alex", 42))
print(createPassword("Mia"))
print(createPassword("Alex", 42, "DRAGON"))