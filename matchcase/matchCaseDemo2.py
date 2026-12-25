season = input("enter season")

match season:
    case "winter":
        print("cold..")
    case "monsoon":
        print("rain..")    
    case "summer":
        print("hit")
    case _:
        print("invalid season")        
        