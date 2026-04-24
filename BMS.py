class sbi:
    def sbibank(self,accno):
       self.accno=accno
       lsaccno=[22,333,33,788,34566]
       lsname =["a","b","c","d","e"]
       print(accno)
       for i in lsaccno:
           if(accno==i):
               x=lsaccno.index(accno)
               print("your name",lsname[x])
               break
           else:
               print("not match")
ob=sbi()
ob.sbibank(333)