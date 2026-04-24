try:
    a=int(input("enter number: "))
    if (a<18):
     raise ValueError
    else:
        print("eligble to vote")
except ValueError:
    print("not eligible")        
finally:
    print("back to top")