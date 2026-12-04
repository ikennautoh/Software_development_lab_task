import calendar
from datetime import date

userYear = int(input("Enter a year: "))
if userYear <= 1 or userYear >= 9999:
    print("Sorry, please enter a valid year. ")
else:
    for month in range(1, 13):
        monthDays = calendar.monthrange(userYear, month)
        print(f" {calendar.month_name[month]} {userYear} : {monthDays[1]} days")

