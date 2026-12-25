print(f" Press 1 for Add :\n Press 2 for Sub \n Press 3 for Mul \n Press 4 for Div")
choice = int(input("enter choice ::: "))

match choice:
    case 1:
        print("add called..")
        print("add block...")    
        #...add
        #...
    case 2:
        print("sub called..")    
    case 3:
        print("Mul called..")    
    case 4:
        print("Div called..") 
    case _:
        print("invalid choice::")       
        