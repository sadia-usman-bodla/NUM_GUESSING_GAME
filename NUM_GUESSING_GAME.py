import random
Computer_number=random.randrange(1,100)
user_input=int(input("Enter your number"))
if user_input>Computer_number:
    print("computer number",Computer_number)
    print("Your guess number is high")
elif Computer_number>user_input:
    print("computer number",Computer_number)
    print("Your guess number is low")  
else:
    print("computer number",Computer_number)
    print("Your guess number is equal")      