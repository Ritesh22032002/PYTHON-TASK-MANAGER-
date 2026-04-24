class myclass:
    def __init__(self,fnm,snm):
        self.fnm=fnm
        self.snm=snm
    print("hello world")
    def myfunc(self):
        print("user defined",self.fnm,self.snm)
ob=myclass("ritesh","chouhan")
ob.myfunc()        