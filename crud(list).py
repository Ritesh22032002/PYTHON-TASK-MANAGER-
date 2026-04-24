list=[]
print("1.create item")
print("2.read item")
print("3.update item")
print("4.delete item")
print("5.exit list")

choice=(input("enter your choice"))
while True:
    if choice=="1":
        item=(input("enter item to add"))
    list.append(item)
    print(f"'{item}' added to the list.")
    if choice=="2":
        index=input("enter index")
        


