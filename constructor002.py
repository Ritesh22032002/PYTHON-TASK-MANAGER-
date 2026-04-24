class myclass:
    def __init__(self):
        print("this is constructor")
    def func(self):
        print("this is normal func")
    def __del__(self):
        print("this is destructor")
ob=myclass()                