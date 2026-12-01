print("Calculator")
number1 = float(input("first number = "))
number2 = float(input("second number ="))
# print("1. Addition ""2. Subraction ""3. Division")
#Cases = Input(int("Choose:"))
# Matchchoice: Caalculation
# case1
# Print(round(number1+Number2))
# Case2
# Print(round(number1-number2))
# Case3
# Print(round(number1/number2))
# Case_
# Print("Invalid Choice")




print("Choose below options:")
# print("a. for addition, " "b. for subraction, " "c. for Division")
Option = input("Choice:")
match Option :
    case "addition":
        print(round(number1+number2))
    case "subraction":
        print(round(number1-number2))
    case "division" :
        print(round(number1/number2))
    case _ :
        print("Invalid choice option")


