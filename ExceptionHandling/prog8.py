try:
    age=int(input("Enter the age:"))
    if age<18:
        raise ValueError("Age must be greater than 18")
except ValueError as e :
    print("Error:",e)
    