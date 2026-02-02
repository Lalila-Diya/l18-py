import calendar
c=calendar.TextCalendar(calendar.SUNDAY)

m=int(input("Enter a month: "))
y=int(input("Enter a year: "))
str = c.formatmonth(y,m)
print("Calendar: ")
print(str)