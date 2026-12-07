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
      fnum = float(input("Enter First Number: "))
   except ValueError:
       print("Not a valid number!") 
       continue
   while True:
        try:
           snum = float(input("Enter Second Number:" ))
           break
        except ValueError:
           print("Not a valid number!")

           
   operation = input("Enter an Operator: ")
   print (calculate(fnum,snum,operation))
   choice = input("Enter Choice: ")
   if choice == "y":
    continue
   else:
    break

