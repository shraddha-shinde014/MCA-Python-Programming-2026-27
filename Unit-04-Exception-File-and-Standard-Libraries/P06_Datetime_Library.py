import datetime

current = datetime.datetime.now()

print("Current Date and Time:", current)

print("Day:", current.day)
print("Month:", current.month)
print("Year:", current.year)

date1 = datetime.date(2026, 1, 1)
date2 = datetime.date(2026, 12, 31)

difference = date2 - date1

print("Date Difference:", difference.days, "days")