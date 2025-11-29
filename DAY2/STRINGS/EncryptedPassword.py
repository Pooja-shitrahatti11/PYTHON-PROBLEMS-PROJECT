password=input("enter the password:")

encryption=password.repalce('1','2')\
                   .repalce('A','B')\
                   .replace('a','@')
password=encryption
print("encrytpted password",password)