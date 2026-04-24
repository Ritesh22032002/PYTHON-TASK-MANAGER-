class myclass:
    def display(self,fname,lname):
        self.fname=fname
        self.lname=lname
    def show(self):
        print("deposit amount and acc number=",self.fname,self.lname)
obj=myclass()
n1=int(input("enter a number: "))
n2=int(input("enter a number: "))
obj.display(n1,n2)
obj.show()