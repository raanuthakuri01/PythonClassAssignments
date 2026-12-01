print("Calculation of two numbers :")
Firstnumber = float((input("First num:")))
Secondnumber = float((input("Second num:")))

print ("Choose and give the command options: ")
print("addition, subtraction, multiplication, division")

Choice = input("command = ")

match Choice :
    case "addition":
        print(round(Firstnumber + Secondnumber))
    case "subtraction":
        print(round(Firstnumber - Secondnumber))
    case "multiplication":
        print(round(Firstnumber * Secondnumber))
    case "division":
        print(round(Firstnumber / Secondnumber))
    case _:
        print("invalid choice")

