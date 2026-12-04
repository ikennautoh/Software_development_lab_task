while (True):
 userInput = input("Choose + or - or / or *: ")
 userNum1 = float(input("Enter first number: "))
 userNum2 = float(input("Enter second number: "))
 try:
  if userInput == "+":
   userTotal = userNum1 + userNum2
   print(userTotal)
  elif userInput == "-":
   userTotal = userNum1 - userNum2
   print(userTotal)
  elif userInput == "*":
   userTotal = userNum1 * userNum2
   print(userTotal)
  elif userInput == "/":
   userTotal = userNum1 / userNum2
   print(userTotal)
 except ZeroDivisionError:
  print("You cannot divide by zero")

 yesNo = input("Do you want another go (y/n): ")
 if (yesNo == 'n'):
  break



