try:
    a=float(input("enter the first number\n"))
    b=float(input("enter the second number"))
    result=a/b
    print("Result:",result)
except ZeroDivisionError:
    print("not divisible by zero\n")

except ValueError:
    print("only accept numerice value\n")
