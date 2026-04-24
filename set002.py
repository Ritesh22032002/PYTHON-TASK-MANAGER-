#s1={1,2,3,4,5,6,7,8,9}
#s2={i for i in range(1,5)}
#print(s2)
#print(s1.intersection(s2))
#print (s1.union(s2))
#print(s1.difference(s2))
#print(s2.difference(s1))


s=set()
print(s)
while(True):
    ch=int(input(" enter your choice : "))
    if ch==1:
        n=int(input("enter number of data : "))
        for i in range(n):
            data=int(input("enter the data : "))
            s.add(data)
            print(s)
    elif(ch==2):
        print(s)
    elif(ch==3):
         n=int(input("enter the data : "))
         for i in range(n):
            data=int(input("enter the data : "))
            s.update(data)
    elif(ch==4):
        n=int(input("enter the data : "))
        for i in range(n):
            data=int(input("enter the data : "))
            s.remove(data)
    else:
          print("invalid number")




