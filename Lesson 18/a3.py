import random
import time

def getRandomDate(s,e):
    print("Printring random date between",s,"and",e,"is:")
    randomGenerator=random.random()
    dateFormat='%m/%d/%Y'
    Sdate=time.mktime(time.strptime(s,dateFormat))
    Edate=time.mktime(time.strptime(e,dateFormat))
    randomTime=Sdate+randomGenerator * (Edate-Sdate)
    randomDate=time.strftime(dateFormat,time.localtime(randomTime))
    return randomDate 

print("Random Date = ", getRandomDate("01/01/2026","12/31/2026"))