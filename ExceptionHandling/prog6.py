try:
    a=int(input("Enter a first number:"))
    b=int(input("Enter a second number:"))

    print("\nAddition:",a+b)
    print("\nsubtraction:",a-b)
    print("\nMultiplication:",a*b)
    print("\ndivision:",a/b)

except ValueError:
    print("Enter valid input")

except ZeroDivisionError:
    print("cannot divide by zero")

except :
    print("Something went wrong")