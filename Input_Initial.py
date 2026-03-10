# welcome
import time

xp_1 = """Welcome To The Site,
Please input the following.....
"""


# so a typewriter effect. as a function, i have no idea how it works
def type(x):
    for char in x:
        print(char, end="", flush=True)
        time.sleep(0.15)


type(xp_1)


# input
# decision time
def new_account():
    Name = input("name Please.. ")
    Age = input("age Please... ")
    Class = input("Are You a Creative OR a Academic person cplease answer.. ")
    # on sunday 25th january 2026, 5 days later this was made on a wednesday
    # i added a loop to help when an input is blank
    while Name == "":
        print("please input name")
        Name = input("name Please.. ")

    while Age == "":
        print("please input Age")
        Age = input("age Please... ")

    while Class == "":
        print("please input class")
        Class = input("Are You a Creative OR a Academic person cplease answer.. ")
    else:
        print("corrections made...")

    # serial number generator for record purpose
    codec = len(Name) + len(Age) + len(Class)
    # printing final information
    Info_compile = [
        f"Name = {Name}",
        f"Age = {Age}",
        f"Class = {Class}",
        f"S/N(unique code) = {codec}",
    ]
    print("Loading Info....")
    print(f"synching {Info_compile}")
    # print("loading information...",
    #       f"Name={Name}",
    #       f"Age={Age}",
    #       f"Class={Class}")
    # File Handeling
    Storage = "Confidential.txt"
    # /n is like line break
    # note "w" should only be used to write/create a file, it kept causing data wipe
    # while "a" can add info to a file
    with open("Confidential.txt", "a") as file:
        file.write(f"User Info-{codec}\n")
        file.write(f"Name = {Name}\n")
        file.write(f"Age = {Age}\n")
        file.write(f"Class = {Class}\n")
        # to add space between new inputs
        # use \ instead of / for \n
        file.write("\n")
        print(f"Storage {Storage} Was Updated..")


start = """firstly do you have an account
"""
type(start)
choice = input("Yes or No? ")
type(choice)
if choice == "No":
    print("Oh that complicates things.")
    (print("hmmm... to start."))
    new_account()
elif choice == "Yes":
    print("welcome")


"""My future plan, ill turn the above code into a function and find a way to make users answer if they 
have an account
maybe through conditional statements and then find a way to retrive the info through file reading"""
# on sunday 25th january 2026, 5 days later this was made on a wednesday
# i added a loop to help when an input is blank
# um it printed corrections made 3 times well maybe i should make it one while statement
# but how?
# while Name == "" :
#     print("please input name")
#     Name = input("name Please.. ")
# else:
#     print("corrections made...")
# while Age == "" :
#     print("please input Age")
#     Age = input("age Please... ")
# else:
#     print("corrections made...")
# while Class == "" :
#     print("please input class")
#     Class = input("Are You a Creative OR a Academic person cplease answer.. ")
# else:
#     print("corrections made...")
# this is the original code
# oh its cuz of of the else statements there where 3
# while Name == "" :
#     print("please input name")
#     Name = input("name Please.. ")

# while Age == "" :
#     print("please input Age")
#     Age = input("age Please... ")

# while Class == "" :
#     print("please input class")
#     Class = input("Are You a Creative OR a Academic person cplease answer.. ")
# else:
#     print("corrections made...")
# current code
# maybe i should change some whiles to elif
# oh an if statement needs to be there first,thats dissapointing.
# next ill try and make it read the file and detect if some info has been writing before.
# well until the next time.
# so i added a typewriter on sunday 1st of february.
# for some reason the function has to be called immedeately after what i want it to affect
# and doesnt works for inputs
# am i ever going to do the login? or file reading
# find out on the next episode of dbz.
# i also need to add the effects to other stuff oh well, and i made most of them prints instead of variables
