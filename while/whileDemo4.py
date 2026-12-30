#123 --> 321

no=121
temp = no
rev = 0
#123!=0
while no!=0:
    #3,2,1
    rem = no %10
    #rev = (0)+3 = 3
    #rev = (30)+2 = 32
    #rev = (32*10) +1 = 321 
    rev = (rev *10) +rem
    
    no = no//10

print("rev = ",rev)    

if temp == rev:
    print("no is palindrome")
else:
    print("no is not palindrome")    