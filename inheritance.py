class dadaji:
    def dadaji(self):
        print("this is the property of dadaji")
class betaji(dadaji):
    def betaji(self):
        print("this is property of betaji")
class potaji(betaji):
    def potaji(self):
        print("this is property of potaji")
ob=potaji()
ob.dadaji()
ob.potaji()
ob.betaji()   
          