import time
import datetime
now = datetime.datetime.now()
print("Current Date and Time:", now)
print("Current Year:", now.year)
print("Month of the Year:", now.month)
print("Week Number of the Year:", now.strftime("%U"))
print("Weekday of the Week:", now.strftime("%A"))
print("Day of the Year:", now.strftime("%j"))
print("Day of the Month:", now.day)
print("Day of Week:", now.strftime("%w"))
