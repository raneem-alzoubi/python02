#!/usr/bin/env python3
user_input= int(input("Please enter a number: ")),int(input("Please enter another number: "))
result = user_input[0] * user_input[1]  
print(f"{user_input[0]} x {user_input[1]} = {result}")
if result < 0:
    print("The result is negative.")
elif result == 0:
    print("The result is positive and negative.")   
else:
    print("The result is positive.")
