class User:
    def __init__(self, Name, Password, Id):
        self.Name = Name
        self.Password = Password
        self.Id = Id

    def New_user(cls):
        print("Input The following")
        while True:
            Name = input("Name: ")
            if Name != "":
                break
            print("Please Fill In")
        while True:
            Password = input("Password: ")
            if Password != "":
                break
            print("Please fill in")
        Id = hash(Name + Password)

        # File Writing, wow This Took Way To Long
        with open("User_Data.csv", "a") as file:
            file.write(f"{Name},{Password},{Id}\n")
            print(f"New-User {Name} Recorded.")

    def Login_user(cls):
        print("Input The following")
        while True:
            Name = input("Name: ")
            if Name != "":
                break
            print("Please Fill In")
        while True:
            Password = input("Password: ")
            if Password != "":
                break
            print("Please fill in")
        with open("User_Data.csv", "r") as file:
            for line in file:
                stored_Name, stored_Password, stored_Id = line.strip().split(",")

                if stored_Name == Name and stored_Password == Password:
                    print(f"Welcome Back User:-  {Name} ")

    @classmethod
    def Create_user(cls):
        print("Welcome!!!!!! ")
        print("do You Have An Account")
        print("""1.Yes
2.No""")
        ans = input("please select between 1&2 ")
        if ans == "1":
            print("welcome user")
            cls.Login_user(cls)
        elif ans == "2":
            cls.New_user(cls)

    def user_return(cls):
        print(f" New User Created: {cls.Name}|{cls.Password}")


# # Input file handling
# class User_data(User):
#     def Data_Store():
#         with open("User_Data.csv","a") as file:
#             file.write(f"{User.Name},{User.Password},{User.Id}")

Login = User.Create_user()
