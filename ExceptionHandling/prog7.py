try:
    num=int(input("Enter a Number:"))
    result=100/num
    print("Result:",result)
except ValueError:
    print("Enter valid Number")

except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Calculation Completed")