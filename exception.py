try:
    a=int(input("enter the first number\n"))
    b=int(input("enter the second number\n"))
    c=a/b
except ZeroDivisionError:
    print("divisible by zero")

else:
    print("Result:",c)

finally:
    print("executed")