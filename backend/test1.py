def calculate (fnum, snum, operation):
 if operation == "+":
    return fnum + snum
 elif operation == "-":
    return fnum - snum
 elif operation == "/":
   if snum == 0:
     return "error"
   else:
     return fnum / snum
 elif operation == "*":
   return fnum * snum
 else:
   return "Unknown operation"

while True:
 try:
    fnum = int(input("Enter first number: "))
    print("First number is: ")
 except ValueError:
    print("Thats not a number")
    break
 try:
  snum = int(input("Enter second number: "))
  print("Second number is: ")
 except ValueError:
  print("Thats not a number")

 operator = input("Enter operator: +,-,/,*")


 print(calculate(fnum,snum, operator))
