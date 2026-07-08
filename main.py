import random

still_on= True
user_list= ["hi", "hello", "hey"]
response= ["How are you today", "How are doing", "Hey dear"]
exit_commands= ["bye", "quit", "exit"]

user= input("user_input: ")
for i in user_list:
    if user.lower() == i.lower():
        print(response[random.randint(0, len(response)-1)])
for i in exit_commands:
    if user.lower() == i.lower():
         exit()


# while still_on:
#     user= input("user_input: ")
#     if user == user_list:
#         still_on= False
#         print("Yes")