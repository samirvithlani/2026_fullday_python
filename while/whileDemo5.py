#10 15 : LCM
#1 % 10==0 and 1 % 15==0
#10 % 10 ==0 and 10 % 15 ==0
#15 %10 ==0 and 15 % 15 ==0
#20 % 10 ==0 and 20%15==0
#30%10 ==0 and 30%15 ==0
#10  15
#20  30
#30  45
#40

no1 = 10
no2 = 15
#lcm = 1
if no1>no2:
    lcm = no1
else:
    lcm = no2    
while True:
    # 1 % 10 ==0 and 1%15 =0
    if lcm % no1 ==0 and lcm % no2 ==0:
        break
    lcm+=1 #2

print("lcm= ",lcm)    