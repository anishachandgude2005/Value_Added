print("program Started")
print("welcome")
try:
    num=int(input("Enter a Number:"))
    result=100/num
    print("Result",result)
#except ValueError:
#    print("Please enter a  valid number")
#except ZeroDivisionError:
 #   print("you cannot divide by zero")
#else:
 #   print("program executed successfully")
finally:
    print("This is mandatory block")