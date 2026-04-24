import mysql.connector
print("Connection successful")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="python"
)
mycursor = mydb.cursor()
print("Record Management System")
print("1. Insert Record")
print("2. Show Records")
print("3. Update Record")
print("4. Delete Record")
ch =int(input("Enter your choice (1/2/3/4): "))
if ch == 1:
    name = input("Enter name: ")
    address = input("Enter address: ")
    age = input("Enter age: ")
    id = input("Enter id: ")
    sql = "INSERT INTO data3 (name, address, age, id) VALUES (%s, %s, %s, %s)" 
    value = (name, address, age, id)
    mycursor.execute(sql, value)
    mydb.commit()
    print("Record added successfully.")


elif ch == 2:
    show = "SELECT * FROM data3"
    mycursor.execute(show)
    results = mycursor.fetchall()
    for row in results:
     print(row)

elif ch == 3:
    name = input("Enter name to update: ")
    address = input("Enter new address: ")
    age = input("Enter new age: ")
    id = input("Enter new id: ")
    update = "UPDATE data3 SET address=%s, age=%s, id=%s WHERE name=%s"
    value = (address, age, id, name)
    mycursor.execute(update, value)
    mydb.commit()
    print("Record updated successfully.")

elif ch == 4:
    name = input("Enter name to delete: ")
    delete = "DELETE FROM data3 WHERE name=%s"
    mycursor.execute(delete,(name,))
    mydb.commit()
    print("deleted successfully")
else:
    print("Invalid choice.")
