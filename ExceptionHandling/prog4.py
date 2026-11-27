try:
    amount=5000
    withdrawal_amt=int(input("Enter a value do you want to withdraw:"))
    if withdrawal_amt<0:
        raise ValueError("Enter a amount greater than zero")
    if withdrawal_amt>amount:
        raise ValueError("your entered amount is exceed from your current balance")
except ValueError as e:
    print("Error",e)
except:
    print("Something went wrong")

else:
    amount-=withdrawal_amt
    print("Remaining Balance:",amount)
    print("Transaction successfull")

finally:
    print("finally block")
print("last")