choice = input(f"press y for continue press n for exit :: ")

match choice:
    case "y" | "Y" | "yes" | "YES":
        print("continue")
    case "n" | "N" | "NO" | "no":
        print("exit")
    case _: #default same as switch case
        print("invalid choice")    