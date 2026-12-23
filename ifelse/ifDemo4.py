#nested if else:
age = 17
x=0
if age>=18:
    print("user is eleigible for DL:")
    if age>=21:
        print("user is eligible for Marrgie::")
    else:
        print("user is not eligible for marrige::")    
        x=21
        x = x - age
        print(f"after {x} years you are eligible for marrige")

else:
    print("user is not eligible for DL:")    
    x = 18
    x = x -age
    print(f"after {x} years you are eligible for DL")
    if age>=16:
        print("user is eligible for L DL")
    else:
        print("user can ride cycle")
    