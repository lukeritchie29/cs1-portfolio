#UserInformation

"""This program prompts a user for information on people and organizes it until the user is done entering"""


class UserInformation:
    """UserInformation class will be used to store and print the first name, last name, street adress, user town, 
    user state, user email"""
    
    def __init__(self, UserFirstName, UserLastName, UserStreetAddress, UserTown, UserState, UserEmail):
        self.UserFirstName = UserFirstName
        self.UserLastName = UserLastName
        self.UserStreetAddress = UserStreetAddress
        self.UserTown = UserTown
        self.UserState = UserState
        self.UserEmail = UserEmail
    
    
    
    def DisplayName(self):
        """This method will print the user's name in uppercase letters with the last name first"""
        self.UserFirstName = self.UserFirstName.upper()
        self.UserLastName = self.UserLastName.upper()
        print(f"{self.UserLastName},{self.UserFirstName}")
        
    def DisplayAddress(self):
        """This method will print the user's address as we would normally see it written"""
        self.UserStreetAddress = self.UserStreetAddress.upper()
        self.UserTown = self.UserTown.upper()
        self.UserState = self.UserState.upper()
        print(f"{self.UserStreetAddress}\n{self.UserTown},{self.UserState}")
        
    
        
    
decision = input("Enter STOP to end. Press any key + ENTER to continue: ")
decision = decision.upper()
counter = 1
while decision != "STOP":
    UserFirstName = input("Enter your first name: ")
    UserLastName = input("Enter you last name: ")
    UserStreetAddress = input("Enter your street address: ")
    UserTown = input("Enter your town: ")
    UserState = input("Enter your state: ")
    UserEmail = input("Enter your email: ")
    user = UserInformation(UserFirstName, UserLastName, UserStreetAddress, UserTown, UserState, UserEmail)
    
    print(f"User {counter}:")
    user.DisplayName()
    user.DisplayAddress()
    print(UserEmail)
    
    counter += 1
    decision = input("Enter STOP to end. Press any key + ENTER to continue: ")
    decision = decision.upper()
    


    
        