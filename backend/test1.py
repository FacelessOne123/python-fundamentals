def calculate (a , b , operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "/":
        if b == 0:
         return "Error"
        else:
         return a / b
    elif operation == "*":
         return a * b









print(calculate(10,5, "+")) # print 15
print(calculate(10,0, "/")) # print error