
from art import logo

#Add
def add(n1, n2):
    return n1+n2

#Subtract
def subtract(n1, n2):
    return n1 - n2

#Multiply
def multiply(n1, n2):
    return n1 * n2

#Divide
def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():

    print(logo)

    num1 = float(input("Whats the first number?: "))
    print("+ \n- \n* \n/")

    should_continue = True
    while should_continue:
        operation_symbole = input("Pick an operation: ")
        num2 = float(input("What's the next number?: "))
        function = operations[operation_symbole]
        answer = function(num1, num2)

        print(f"{num1} {operation_symbole} {num2} = {answer}")

        x = input(f"Type 'y' to continue calculation with {answer},\n or type 's' to start new claculaton,\n and for exit type 'n': ")
        if x == "y":
            num1 = answer
        elif x == "s":
            should_continue = False
            calculator()
        else:
            should_continue = False


calculator()