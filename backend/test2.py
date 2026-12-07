def calculate(fnum, snum, operation):
    if operation == "+":
        return fnum + snum
    elif operation == "-":
        return fnum - snum
    elif operation == "*":
        return fnum * snum
    elif operation == "/":
        if snum == 0:
            return "Error Cannot divide by 0"
        else:
            return fnum / snum
    else:
        return "Unknown Operation"


while True:
    while True:
     try:
        fnum = float(input("Enter First Number: "))
        break
     except ValueError:
        print("Not a valid number!")
    while True:
        try:
            snum = float(input("Enter Second Number:"))
            break
        except ValueError:
            print("Not a valid number!")
    while True:
      operation = input("Enter an Operator: ")
      if operation in ["+", "-", "/", "*"]:
       break
      else:
         print("Choose in +,-,/,*")
      
    print(calculate(fnum, snum, operation))
    choice = input("Again? Y/N: ").upper()
    if choice == "Y":
       continue
    else:
       break

    
