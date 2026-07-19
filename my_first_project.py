a = float(input("Enter a number"))
b = float(input("Enter another number"))
sign = input("enter an operation (+ , - , / , *,** , ):")
if sign == " +":
  print(a+b)
elif sign == " -":
  print (a-b)
elif sign == " *":
  print(a*b)
elif sign == " /":
  print(a/b)
elif sign == " **": 
  print(a**b)
else:
    print("Invalid operation")