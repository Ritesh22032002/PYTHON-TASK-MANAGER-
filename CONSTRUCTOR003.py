class myclass:
    def func1(self):
        print("this is base or parent class property")
class myclassb(myclass):
    def func2(self):
        print("this is derived or child")
obj=myclassb()
obj.func2()  
obj.func1()              
        