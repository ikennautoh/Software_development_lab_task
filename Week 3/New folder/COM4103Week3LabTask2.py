userInput= input("Are you sure you want to delete the record? (y/n): ").lower()
if userInput == "y":
    print("Record deleted")
elif userInput == "n":
    print("Record not deleted")
else:
    print("Invalid input")
