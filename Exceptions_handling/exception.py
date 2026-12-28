x=input ("Enter number1:" )
y= input ("Enter number2:" )

try:
    z= int(x) / int(y)
except TypeError as e:
    print("Type error exception")
    z = None
except ZeroDivisionError as e:
    print("Cannot divide by zero.")
    z = None
print("Division is: ", z   )
