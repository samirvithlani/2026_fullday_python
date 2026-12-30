#000
#001
#002
#003
#004
#005
#006
#007
#008
#009
#010
#011
#999

first = 0
middle = 0
last = 0

while first<=9:
    print(first,middle,last)
    last = last+1
    if last==10:
        last=0
        middle+=1
    if middle==10:
        middle=0
        first+=1

            
