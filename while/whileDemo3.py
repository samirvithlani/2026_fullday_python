#123 = 6

no = 1634
sum=0

while no!=0:
    rem = no % 10
    sum = sum +rem
    #sum = sum + rem**3
    #sum = sum + rem**digit
    no = no //10

print(sum)    

# rem = no % 10 #3
# sum = sum + rem #3
# no = no //10 #12

# #12
# rem = no %10 #2
# sum = 3 + 2  #5
# no = no //10 #1

# #1
# rem = no % 10 #1
# sum =  5 + 1  #6
# no = no //10 # 0 


