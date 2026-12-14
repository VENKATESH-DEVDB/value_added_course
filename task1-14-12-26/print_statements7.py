def claculator(a,b,c):
    match c:
        case "+":
            print(a+b)
        case "-":
            print(a-b)
        case "*":
            print(a*b)
        case "/":
            print(a/b)
        case "//":
            print(a//b)
        case _ :
            print("invalid operator")
n1= int(input("Enter your number"))
n2 = int(input("enter the secod number"))
operator = input("Enter the opertator")

claculator(n1,n2,operator)

