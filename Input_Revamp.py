class User:
    def __init__(self, Name, Password, Id):
        self.Name = Name
        self.Password = Password
        self.Id = Id

    # second idea input in a function
    def Welcome(self):
        print("Welcome!!!!!! ")
        print("Input The following")
        self.Name = input("Name: ")


# first idea put input in each parameter
Login = User(input("Name: "), input("Password: "), input("id: "))
Login.Welcome()
