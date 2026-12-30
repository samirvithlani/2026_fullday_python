#take no from user and find factorial of it
#5 ->5* $*3*2*1 = 120

no = int(input("enter no"))
fact =1
for i in range(1,no+1):
    fact = fact * i

print(fact)    
    