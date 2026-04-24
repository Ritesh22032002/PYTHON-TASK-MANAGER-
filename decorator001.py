def dec(func):
    def inner(name):
     if name=="ritesh":
      print("hello",name,"how are you")
     else:
      func(name)
    return inner
@dec
def myfunc(name):
    print(name,"get out")
myfunc("ritesh chouhan")