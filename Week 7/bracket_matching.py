# Create an empty stack
stack = []

# Match each closing bracket to its opening bracket
brackets = {
    ')': '(',
    ']': '[',
    '}': '{'
}

# Ask the user to enter an expression
expression = input("Enter an expression: ")

# Check each character
for bracket in expression:

    # Add opening brackets to the stack
    if bracket in "([{":
        stack.append(bracket)

    # Check closing brackets
    elif bracket in ")]}":

        if not stack or stack[-1] != brackets[bracket]:
            print("Not balanced")
            break

        stack.pop()

else:
    # Check if there are any brackets left
    if not stack:
        print("Balanced")
    else:
        print("Not balanced")