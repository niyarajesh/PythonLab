import calendar
year=int(input("Enter year:"))
if calendar.isleap(year):
	print(year,"is leap year")
else:
	print(year,"is not leap year")
