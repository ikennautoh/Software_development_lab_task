
# Create the book list
libraryBooks = [
    "Python Basics",
    "Data Science",
    "Web Development"
]


# Display all books
def displayBooks(libraryBooks):
    if len(libraryBooks) == 0:
        print("No books available")
    else:
        for bookIndex in range(len(libraryBooks)):
            print(bookIndex, ":", libraryBooks[bookIndex])


# Add one book
def addBook(libraryBooks, bookTitle):
    libraryBooks.append(bookTitle)
    print("Book added successfully")


# Add multiple books
def addMultipleBooks(libraryBooks, newBooks):
    libraryBooks.extend(newBooks)
    print("Books added successfully")


# Insert a book
def insertBook(libraryBooks, bookIndex, bookTitle):
    if 0 <= bookIndex <= len(libraryBooks):
        libraryBooks.insert(bookIndex, bookTitle)
        print("Book inserted successfully")
    else:
        print("Invalid index")


# Search for a book
def searchBook(libraryBooks, bookTitle):
    if bookTitle in libraryBooks:
        return libraryBooks.index(bookTitle)
    else:
        return -1


# Count how many times a book appears
def countBooks(libraryBooks, bookTitle):
    return libraryBooks.count(bookTitle)


# Search using a for loop
def linearSearchBook(libraryBooks, bookTitle):
    for bookIndex in range(len(libraryBooks)):
        if libraryBooks[bookIndex] == bookTitle:
            return bookIndex

    return -1


# Remove a book by title
def removeBook(libraryBooks, bookTitle):
    if bookTitle in libraryBooks:
        libraryBooks.remove(bookTitle)
        print("Book removed successfully")
    else:
        print("Book not found")


# Remove a book by position
def removeBookAt(libraryBooks, bookIndex):
    if 0 <= bookIndex < len(libraryBooks):
        removedBook = libraryBooks.pop(bookIndex)
        print("Removed:", removedBook)
    else:
        print("Invalid index")


# Clear all books
def clearBooks(libraryBooks):
    libraryBooks.clear()
    print("All books removed")


# Sort books alphabetically
def sortBooks(libraryBooks):
    libraryBooks.sort()
    print("Books sorted alphabetically")


# Sort books backwards alphabetically
def sortBooksDescending(libraryBooks):
    libraryBooks.sort(reverse=True)
    print("Books sorted in descending order")


# Reverse the book list
def reverseBooks(libraryBooks):
    libraryBooks.reverse()
    print("Book order reversed")


# Create a backup
def backupBooks(libraryBooks):
    backupBooksList = libraryBooks.copy()
    print("Backup created successfully")
    return backupBooksList


# Restore the backup
def restoreBooks(libraryBooks, backupBooksList):
    libraryBooks.clear()
    libraryBooks.extend(backupBooksList)
    print("Library restored successfully")


# Display the menu
def showMenu():
    print()
    print("===== LIBRARY BOOK MANAGEMENT SYSTEM =====")
    print("1. Display books")
    print("2. Add a book")
    print("3. Add multiple books")
    print("4. Insert a book")
    print("5. Remove a book")
    print("6. Remove book by position")
    print("7. Search for a book")
    print("8. Count book occurrences")
    print("9. Sort books")
    print("10. Sort books backwards")
    print("11. Reverse books")
    print("12. Backup library")
    print("13. Restore library")
    print("14. Clear library")
    print("0. Exit")


# Main program
def main():

    backupBooksList = None

    while True:

        showMenu()

        menuChoice = input("Enter your choice: ")

        # Display books
        if menuChoice == "1":
            displayBooks(libraryBooks)

        # Add one book
        elif menuChoice == "2":
            bookTitle = input("Enter book title: ")

            if bookTitle != "":
                addBook(libraryBooks, bookTitle)
            else:
                print("Book title cannot be empty")

        # Add multiple books
        elif menuChoice == "3":
            newBooks = []

            for number in range(3):
                bookTitle = input("Enter book title: ")
                newBooks.append(bookTitle)

            addMultipleBooks(libraryBooks, newBooks)

        # Insert a book
        elif menuChoice == "4":
            bookTitle = input("Enter book title: ")
            bookIndex = int(input("Enter position: "))

            insertBook(libraryBooks, bookIndex, bookTitle)

        # Remove a book
        elif menuChoice == "5":
            bookTitle = input("Enter book title to remove: ")

            removeBook(libraryBooks, bookTitle)

        # Remove book by position
        elif menuChoice == "6":
            bookIndex = int(input("Enter position to remove: "))

            removeBookAt(libraryBooks, bookIndex)

        # Search for a book
        elif menuChoice == "7":
            bookTitle = input("Enter book title to search: ")

            bookIndex = linearSearchBook(libraryBooks, bookTitle)

            if bookIndex != -1:
                print("Book found at index:", bookIndex)
            else:
                print("Book not found")

        # Count books
        elif menuChoice == "8":
            bookTitle = input("Enter book title: ")

            totalBooks = countBooks(libraryBooks, bookTitle)

            print("Number of copies:", totalBooks)

        # Sort books
        elif menuChoice == "9":
            sortBooks(libraryBooks)
            displayBooks(libraryBooks)

        # Sort books backwards
        elif menuChoice == "10":
            sortBooksDescending(libraryBooks)
            displayBooks(libraryBooks)

        # Reverse books
        elif menuChoice == "11":
            reverseBooks(libraryBooks)
            displayBooks(libraryBooks)

        # Create backup
        elif menuChoice == "12":
            backupBooksList = backupBooks(libraryBooks)

        # Restore backup
        elif menuChoice == "13":
            if backupBooksList is not None:
                restoreBooks(libraryBooks, backupBooksList)
            else:
                print("No backup available")

        # Clear library
        elif menuChoice == "14":
            answer = input("Are you sure? (y/n): ")

            if answer.lower() == "y":
                clearBooks(libraryBooks)
            else:
                print("Library was not cleared")

        # Exit program
        elif menuChoice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


# Run the program
if __name__ == "__main__":
    main()
