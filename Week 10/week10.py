# Week 10 - Sensitive Data Protection

# Staff details
staff = {
    "drSmith": {
        "password": "Cardiology123",
        "email": "drSmith@hospital.nhs",
        "role": "doctor",
        "department": "cardiology"
    },

    "admin": {
        "password": "Admin123",
        "email": "admin@hospital.nhs",
        "role": "admin",
        "department": "administration"
    }
}


# Login
print("===== HOSPITAL LOGIN =====")

attempts = 3
loggedIn = False

while attempts > 0:

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in staff and staff[username]["password"] == password:

        print("Login successful!")
        loggedIn = True
        break

    else:
        attempts = attempts - 1
        print("Incorrect username or password.")
        print("Attempts remaining:", attempts)


# Only continue if login is successful
if loggedIn:

    userIdentity = staff[username]["email"]
    userRole = staff[username]["role"]
    userDepartment = staff[username]["department"]

    print("\nWelcome to the hospital system.")

    # Patient information
    patientData = ""
    encryptedData = ""
    decryptedData = ""

    # Store encryption details
    storedIdentity = ""
    storedSignature = 0

    # Audit log
    auditLog = []

    running = True

    # Main menu
    while running:

        print("\n===== HOSPITAL MENU =====")
        print("1. Enter or update patient details")
        print("2. Encrypt patient data")
        print("3. Decrypt patient data")
        print("4. Convert patient data")
        print("5. Show staff details and permissions")
        print("6. Exit")

        choice = input("Choose an option: ")

        # Option 1 - Enter patient details
        if choice == "1":

            print("\nEnter patient details:")

            fullName = input("Full name: ")
            dateOfBirth = input("Date of birth (YYYY-MM-DD): ")
            placeOfBirth = input("Place of birth: ")
            countryOfBirth = input("Country of birth: ")
            address = input("Full address: ")

            # Store all patient details together
            patientData = (
                "Name: " + fullName +
                ", Date of birth: " + dateOfBirth +
                ", Place of birth: " + placeOfBirth +
                ", Country of birth: " + countryOfBirth +
                ", Address: " + address
            )

            # Clear old encryption after updating details
            encryptedData = ""
            decryptedData = ""
            storedIdentity = ""
            storedSignature = 0

            print("\nPatient details saved.")

        # Option 2 - Encrypt patient data
        elif choice == "2":

            if patientData == "":
                print("Please enter patient details first.")

            else:

                # Caesar cipher encryption
                encryptedData = ""

                for character in patientData:
                    encryptedData = encryptedData + chr(ord(character) + 3)

                # Store the staff identity
                storedIdentity = userIdentity

                # Create a simple digital signature
                storedSignature = 0

                for character in encryptedData:
                    storedSignature = storedSignature + ord(character)

                auditLog.append(username + " encrypted patient data.")

                print("\nPatient data encrypted successfully.")
                print("Encrypted data:", encryptedData)

        # Option 3 - Decrypt patient data
        elif choice == "3":

            # Check staff role and department
            if userRole != "doctor" and userRole != "nurse":
                print("Access denied. Only doctors and nurses can decrypt data.")

            elif userDepartment != "cardiology":
                print("Access denied. Wrong department.")

            elif encryptedData == "":
                print("There is no encrypted patient data.")

            else:

                # Check staff identity (IBE)
                if userIdentity != storedIdentity:

                    print("Access denied. Staff identity does not match.")

                else:

                    # Check digital signature
                    currentSignature = 0

                    for character in encryptedData:
                        currentSignature = currentSignature + ord(character)

                    if currentSignature != storedSignature:

                        print("WARNING: Patient data may have been changed!")

                    else:

                        print("Data integrity check passed.")
                        print("Patient record appears unchanged.")

                        # Caesar cipher decryption
                        decryptedData = ""

                        for character in encryptedData:
                            decryptedData = decryptedData + chr(ord(character) - 3)

                        print("\nPatient information:")
                        print(decryptedData)

                        auditLog.append(username + " decrypted patient data.")

        # Option 4 - Convert patient data
        elif choice == "4":

            # Only admin can use conversions
            if userRole != "admin":

                print("Access denied. Admin permission required.")

            elif encryptedData == "" and patientData == "":

                print("No patient data available.")

            else:

                print("\nChoose which data to convert:")
                print("1. Encrypted data")
                print("2. Original patient data")

                dataChoice = input("Choose: ")

                if dataChoice == "1" and encryptedData != "":
                    dataToConvert = encryptedData

                elif dataChoice == "2" and patientData != "":
                    dataToConvert = patientData

                else:
                    dataToConvert = ""

                if dataToConvert != "":

                    print("\nNumber format conversions:")

                    for character in dataToConvert:

                        number = ord(character)

                        print("\nCharacter:", character)
                        print("Decimal:", number)
                        print("Binary:", bin(number))
                        print("Octal:", oct(number))
                        print("Hexadecimal:", hex(number))

                    auditLog.append(username + " converted patient data.")

                else:
                    print("Invalid choice or no data available.")

        # Option 5 - Show staff details
        elif choice == "5":

            print("\n===== STAFF INFORMATION =====")
            print("Username:", username)
            print("Identity:", userIdentity)
            print("Role:", userRole)
            print("Department:", userDepartment)

            print("\nPermissions:")

            if userRole == "doctor" or userRole == "nurse":
                print("- Can decrypt patient data.")

            if userRole == "admin":
                print("- Can convert patient data.")
                print("- Can view the audit log.")

                print("\n===== AUDIT LOG =====")

                if len(auditLog) == 0:
                    print("No actions recorded.")

                else:
                    for record in auditLog:
                        print(record)

        # Option 6 - Exit
        elif choice == "6":

            print("Exiting hospital system.")
            running = False

        else:

            print("Invalid choice. Please try again.")

else:

    print("\nToo many incorrect attempts.")
    print("Access denied.")