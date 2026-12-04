
# Display welcome message
def welcome():
    print("Welcome to the Student Grade Calculator")


# Calculate average mark
def calculateAverage(mark1, mark2, mark3):
    average = (mark1 + mark2 + mark3) / 3
    return average


# Check if student passed or failed
def checkResult(average):
    if average >= 40:
        return "PASS"
    else:
        return "FAIL"


# Main program
welcome()

# Ask for student name
name = input("Enter student name: ")

# Ask for three marks
mark1 = float(input("Enter first mark: "))
mark2 = float(input("Enter second mark: "))
mark3 = float(input("Enter third mark: "))

# Calculate average
average = calculateAverage(mark1, mark2, mark3)

# Check result
result = checkResult(average)

# Display student report
print()
print("Student Report")
print("-------------------------")
print("Name:", name)
print("Average Mark:", round(average, 1))
print("Result:", result)
