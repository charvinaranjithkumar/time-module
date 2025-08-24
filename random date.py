import random
import time
def date(start,end):
    print("Printing random date between",start,"and",end)
    rg=random.random()
    date_format="%m-%d-%Y"
    st=time.mktime(time.strptime(start,date_format))
    et=time.mktime(time.strptime(end,date_format))
    rtime=st+rg*(et-st)
    rdate=time.strftime(date_format,time.localtime(rtime))
    return rdate
print("Random date is: ", date("1-1-2011","1-1-2025"))