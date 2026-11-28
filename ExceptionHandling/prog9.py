class InsufficientBalanceError(Exception):
    pass

balance=1000
try:
    withdrawl_amt=int(input("Enter Withdrawal amount:"))
    if withdrawl_amt>balance:
        raise InsufficientBalanceError("Balance is Insufficient")
    balance-=withdrawl_amt
    print("Remaining Balance:",balance)
except InsufficientBalanceError as e:
    print("Error:",e)
except ValueError as e:
    print("Error:",e)
finally:
    print("Transaction completed")
