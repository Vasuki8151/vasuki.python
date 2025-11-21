#Date time format
from datetime import datetime as d
x = d.now()
y = x.timetuple()
print("Time tuple=",y[3],":",y[4])
print("Date Tuple=",y[2])
print("year=",y[0])
print("month of year=",y[1])
print("Day of the month=",y[2])
print("Day of the week =",y[6])
print("week number of the year=",x.strftime("%U"))
print("weekday of the weak=",x.strftime("%w"))
print("Day of year=",x.strftime("%j"))

#leap year
from datetime import datetime as d
year = 2001
if x == 366:
    print(year,"It,s a leap year")
else:
    print(year,"It,s not a leap year")


#string to date time
from datetime import datetime as d
x = "21 June,2018"
print("string_to_date_time is=",d.strptime(x,"%d %B,%Y"))

#current time
from datetime import datetime as d
x = d.now()
print("time=",x.time())

#string to datetime
from datetime import datetime as d
x = "July 1 2014 2:43PM"
print("string_to_date_time=",d.strptime(x,"%B %d %Y %H:%M%P"))


#Timedelta
from datetime import datetime as d,timedelta
Time_date = d.now()
y = Time_date - timedelta(days=5)
print("5 days before=", y)

#timedelta
from datetime import datetime as d,timedelta
Time_data =d.now()
yesterday = Time_date -timedelta(days=1)
Tommorow = Time_date + timedelta(days =1)

print("yesterday=",yesterday.strftime("%y-%M-%d"))
print("Today=",Time_date.strftime("%y-%M-%d"))
print("Tommorow=",Tommorow.strftime("%y-%M-%d"))

#add 5 seconds
from datetime import datetime as d,timedelta
Time_date = d.now()
x = Time_date + timedelta(seconds=5)
print("Add 5 seconds=",x.strftime("%H:%S"))

#Milliseconds
from datetime import datetime as d
x = d.now()
print("Currect Milliseconds=",x.timestamp())

#week number
from datetime import datetime as d
x = d.now()
print("week number of the year=",x.strftime("%U"))

#add years
from datetime import datetime,timedelta
given_date = datetime(2010, 10, 26)
year_values = [1, 2, 0, -1]
for y in year_values:
    days_to_add = y * 365
    new_date = given_date + timedelta(days= days_to_add)
    print("updated_date=",new_date)


#two days
from datetime import datetime as d
x = d(2002,2,28)
y = d(2001,2,28)
Difference_time = x - y
print("Difference_time=",Difference_time)

#Difference dates
from datetime import datetime as d
x = d(2025,10,24,10,40,45)
y = d(2023,12,31,2,20,25)
z = x - y
print("Difference dates=",z)

#Age in year
from datetime import date
today = date.today()
birth_year = 1990
birth_month = 5
birth_day = 17
age = today.year - birth_year - ((today.month, today.day) < (birth_month, birth_day))
print("Age of the year=",age)
