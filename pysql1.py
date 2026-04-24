import mysql.connector
print ("connection succesfull")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="vscode"
)
mycursor= mydb.cursor()
print("Record Management System")
print("1. Insert Record")
print("2. Show Records")
print("3. Update Record")
print("4. Delete Record")
ch=int(input("select number from 1/4: "))
if ch==1:
    name=input("enter name: ")
    age=int(input("enter age: "))
    roll=int(input("enter roll no: "))
    sql= "INSERT INTO TABLE1 (name,age,roll) VALUES(%s,%s,%s)"
    value=(name,age,roll)
    mycursor.execute(sql,value)
    mydb.commit()
    print("Record added successfully.")

elif ch == 2:
    show = "SELECT * FROM table1"
    mycursor.execute(show)
    results = mycursor.fetchall()
    for row in results:
     print(row)

elif ch == 3:
    name = input("Enter name to update: ")
    age = input("Enter new age: ")
    roll = input("Enter new roll: ")
    update = "UPDATE table1 SET age=%s, roll=%s WHERE name=%s"
    value = (age, roll, name)
    value = (age,roll, name)
    mycursor.execute(update, value)
    mydb.commit()
    print("Record updated successfully.")

elif ch == 4:
    name = input("Enter name to delete: ")
    delete = "DELETE FROM table1 WHERE name=%s"
    mycursor.execute(delete,(name,))
    mydb.commit()
    print("deleted successfully")
else:
    print("Invalid choice.")
