from datetime import date,time,datetime

today=date.today()
print("Today's date is", today)
print("Date components: ",today.day,"/",today.month,"/",today.year)
now=datetime.now()
print("Current date and time is", now)