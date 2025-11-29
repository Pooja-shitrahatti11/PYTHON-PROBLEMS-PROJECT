password=input("enter the password: ")

if len(password)<6:
    print("invalid")
else:
    fifth_char=password[4]

    if not(fifth_char.isdigit() and 1<=int(fifth_char)<=5):
        print("invalid")
    else:
        if any(char.isspace() for char in password):
           print("invalid")
        else:
          print("valid")