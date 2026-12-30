# sp = 1
# ep = 10 
# 1 to 10

# sp =10
# ep = 1
# 10 to 1

sp = int(input("enter sp :"))
ep = int(input("enter ep :"))

#10 >1
if sp>ep:
    step = -1
    ep-=1

#1    
else:
    step = 1
    ep+=1

for i in range(sp,ep,step):
    print(i)        