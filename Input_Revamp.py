class User:
    def __init__(self, Name, Password, Id):
        self.Name = Name
        self.Password = Password
        self.Id = Id

    @classmethod
    def Create_user(cls):
        print("Welcome!!!!!! ")
        print("do You Have An Account")
        print("""1.Yes
2.No""")
        ans = input("please select between 1&2 ")
        if ans == "1":
            print("welcome user")
        elif ans == "2":
            print("Input The following")
            Name = input("Name: ")
            Password = input("Password: ")
            Id = hash(Name + Password)
            return cls(Name, Password, Id)

    def user_return(cls):
        print(f" New User Created: {cls.Name}|{cls.Password}")


Login = User.Create_user()
print(f""" New User-Created: 
      ||{Login.Name}||
      ||{Login.Password}||
      ||{Login.Id}||""")
