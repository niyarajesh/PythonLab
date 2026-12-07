import datetime
today=datetime.date.today()
yesterday=today-datetime.timedelta(days=1)
tommorow=today+datetime.timedelta(days=1)
print("Yesterday:",yesterday)
print("Today:",today)
print("Tommorow:",tommorow)


