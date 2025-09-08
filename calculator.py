def calculator():
    try:
        num1 = float(input("Enter a number:"))
        num2 = float(input("Enter a number:"))
        op = input("Enter an operation (+, -, *, /):")
    except ValueError:
        print("Invalid input, please enter a number")
        return #exit function early
    
    if op == "+":
        print(num1+num2)
    elif op == "-":
        print(num1 - num2)
    elif op =="*":
        print(num1*num2)
    elif op =="/":
        if num2 != 0:
            print(num1/num2)
        else:
            print("Error: ZeroDivisionError")
    else:
        print("Invalid Operation")

if __name__ == "__main__":
    while True: #repeat forever until something tells it to stop
        calculator()
        again = input("Do you want to continue (y/n):")
        if again.lower() != "y":
            break
