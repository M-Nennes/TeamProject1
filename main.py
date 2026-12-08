# 8-12-2026

def sub(a, b):
    return a - b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"
 
def multi(a, b):
    return a * b
def add(a, b):
    return a + b

def menu():
    print("---*This is a calculator menu*---")
    print("First, choose the [two argument numbers]")
    print("and then choose the [operation you want to perform based on the numbers below]")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    
    
    a = float(input("Choose first number: "))
    b = float(input("Choose second number: "))
    symbol = float(input("Choose operation: "))

    

    operation_number = symbol
    match operation_number:
        case "1":
            print("You choose addition")
            box1= add(a, b)
            print(box1)
        case "2":
            print("You choose subtraction")
            box2= sub(a, b)
            print(box2)
        case "3":
            print("You choose multiplication")
            box3= multi(a, b)
            print(box3)
        case "4":
            print("You choose division")
            box4= divide(a, b)
            print(box4)

if __name__ == "__main__":
    menu()

