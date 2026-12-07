def calculate(fnum,snum,operation):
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
   try:
      fnum = int(input("Enter First Number: "))
   except ValueError:
       print("Not a valid number!") 
   try:
       snum = int(input("Enter Second Number: "))
   except ValueError:
       print("Not a valid number!")
   try:
       operation = input("Enter Operation: ")
   except ValueError:
       print("Not a operator!")
   print(calculate(fnum,snum,operation))

