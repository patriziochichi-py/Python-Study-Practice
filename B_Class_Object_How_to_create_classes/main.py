# This is how a class is created. the indented pass completes the
# class without actually filling it, to remove errors.
# class User:
#     pass
# init means initialize. it can take some parameters or just write the extra attributes inside the function.
# this is called a Constructor or Initialization.
# It's basically the body of the Class
# Attributes are the variables of the class.
# Methods are the functions of the class. The actions it can do.

class User:
    def __init__(self, user_id, username):
        self.id = user_id
        self.username = username
        self.followers = 0
        self.following = 0

    def follow(self, user):
        self.following += 1
        user.followers += 1


user_1 = User("001", "Patrizio")
user_2 = User("002", "Claudia")

user_1.follow(user_2)



