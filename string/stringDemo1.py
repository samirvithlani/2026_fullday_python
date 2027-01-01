name = "royal technosoft"
print(name)
print(name[0])

l = len(name)
print("len = ",l)

#TypeError: 'str' object does not support item assignment
#name[0] = "#"


# for i in range(0,5):
#     print(name[i])

# for i in range(0,l):
#     print(name[i])


# for i in range(0,len(name)):
#     print(name[i])

#controlled for loop
for i in range(len(name)):
    print(name[i])


#for each loop adv for loop

for i in name:
    print(i)