class myclass:
    def display(self,fname,lname):
        self.fname=fname
        self.lname=lname
        print("hello display func is calling",fname,lname)
obj=myclass()
obj.display("abc","xyz")
