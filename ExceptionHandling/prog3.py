class InvalidAgeError(Exception):
    pass

age=15
try:

    if age<18:
        raise InvalidAgeError("Enter valid age")
    print("Eligible")
except InvalidAgeError as e:
    print("Error:",e)
else:
    print("Access Granted")
finally:
    print("f")