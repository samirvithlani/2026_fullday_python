#and or not

'''
cond1 and cond2

T ----->T ---->T
T------>F----->F
F------------->F

cond1 or cond2
T--------------->T
F------>T------->T
F-------F------->F

'''

isAddahr = True
isPan = False


if isAddahr == True or isPan == True:
    print("room booked...")
else:
    print("room not booked...")    