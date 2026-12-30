#0 1 1 2 3 5 8

a=0
b=1
print(f"{a} {b}",end=" ")
#a = 0,1,1,2
#b = 1,1,2,3
for i in range(1,10):
    #   0 + 1
    #   1 + 1
    #   1 + 2
    sum = a + b 
    print(f"{sum} ",end=" ") #1 2 3 5
    a = b # a = 1,1,2
    b = sum #b =1,2,3
    
    