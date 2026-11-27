try:
    password=input("Enter a password:")
    if len(password)<8:
        raise ValueError("password must contains atleast 8 characters")

    if not password.isalpha():
        raise ValueError("password must contains only characters")
except ValueError as e:
    print("Error:",e)