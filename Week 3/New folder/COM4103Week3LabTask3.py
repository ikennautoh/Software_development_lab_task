from datetime import date

currentYear= date.today().year

while True:
    try:
        userYOB = int(input("Enter your Birth Year: "))
    except ValueError:
        print("Invalid input")
        continue
    if (1900 <= userYOB <= 2011):
        break

    print("Enter a valid Birth Year")

age = currentYear - userYOB
print(f"Your age is {age}")

# userInput = int(input("Enter your date of birth: "))
# if (1900 <= userInput <= 2011):
#     print(" your Birth year is valid")
# else:
#     print(" your Birth year is invalid")
