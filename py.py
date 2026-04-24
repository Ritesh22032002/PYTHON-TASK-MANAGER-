age=int(input("enter age"))
if (age<0):
    print("invalid age")
else:
    if (age<=12):
        print("child age")
    else:
        if(age<=19):
            print("teen age")
        else:
            if (age<=60):
                print("young age")


